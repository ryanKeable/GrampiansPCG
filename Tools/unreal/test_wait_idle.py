import re
from datetime import datetime
from pathlib import Path

import pytest
from wait_idle import BUILD_LINE, has_build_line, is_idle, parse_cpu, watch

FIXTURES = Path(__file__).parent / "fixtures"
SAVED_LOGS = Path(__file__).resolve().parents[2] / "Saved" / "Logs"
NOT_BUILD_KINDS = re.compile(
    r"LogMegaMeshEditor: (Warning: Modifier .* is a BaseModifier|Warning: Pre-v\d+ modifier desc data|Error: Cannot get World)"
)

# Real lines copied from the 2026-12-14 editor logs in Saved/Logs (ignored by git, so copied here).
BUILD = "[2026.12.14-04.09.24:232][ 82]LogMegaMeshEditor: MegaMeshBuild DDC Put c2af58174b58e339e77f6f8149b2e13675f40fa8"
COLLISION = (
    "[2026.12.14-05.08.20:670][201]LogMegaMeshEditor: Display: ConvertMeshToComplexCollision: QEM simplified collision "
    "data, 11.26 seconds, Initial: 326974 verts / 648722 tris"
)
PLACEHOLDER = (
    "[2026.12.14-04.43.45:816][342]LogMegaMeshEditor: Display:     ADDED Placeholder 18D04E "
    "(000001B9155FE700 CompiledSection_Default_PIE)"
)
NOT_BUILDS = [
    "[2026.12.14-08.44.23:096][401]LogMegaMeshEditor: Error: Cannot get World.",
    "[2026.12.14-04.43.50:734][343]LogMegaMeshEditor: Warning: Modifier MegaMeshMeshProvider on actor "
    "Actor_UAID_387C76495919FFCA02_1518529711 is a BaseModifier and will be ignored",
    "[2026.12.14-04.46.46:826][ 67]LogMegaMeshEditor: Warning: Pre-v8 modifier desc data on actor "
    "'Actor_UAID_387C76495919FFCA02_1518520698'",
    "[2026.12.14-04.43.45:816][342]LogWorld: Bringing World /Game/PatchCompare/L_PatchCompare up for play",
]


def test_build_lines_are_recognised() -> None:
    for line in (BUILD, COLLISION, PLACEHOLDER):
        assert has_build_line("noise\n" + line + "\nnoise"), line


def test_warnings_errors_and_other_logs_are_not_builds() -> None:
    for line in NOT_BUILDS:
        assert not has_build_line(line), line


def test_idle_rule() -> None:
    assert not is_idle(now=3, last_build=None, start=0, cores=0.2, quiet=20, max_cores=1)
    assert not is_idle(now=60, last_build=None, start=0, cores=6.0, quiet=20, max_cores=1)
    assert not is_idle(now=29, last_build=24, start=0, cores=0.3, quiet=20, max_cores=1)
    assert is_idle(now=45, last_build=24, start=0, cores=0.3, quiet=20, max_cores=1)


def test_parse_cpu() -> None:
    assert parse_cpu("1234.5\r\n") == 1234.5
    assert parse_cpu("") is None


def stamp(line: str) -> float:
    return datetime.strptime(line[1:24], "%Y.%m.%d-%H.%M.%S:%f").timestamp()


class Replay:
    """A fake editor: each sleep appends the log lines whose time has come and advances CPU by ``cores``."""

    def __init__(self, log: Path, timed: list[tuple[float, str]], cores: float) -> None:
        self.log, self.timed, self.cores = log, timed, cores
        self.t, self.cpu_s = 0.0, 100.0

    def clock(self) -> float:
        return self.t

    def cpu(self) -> float | None:
        return self.cpu_s

    def sleep(self, s: float) -> None:
        due = [line for t, line in self.timed if self.t < t <= self.t + s]
        self.t += s
        self.cpu_s += self.cores * s
        with self.log.open("a", encoding="utf-8") as f:
            f.write("".join(line + "\n" for line in due))


def run(tmp_path: Path, timed: list[tuple[float, str]], cores: float = 0.3, sample: float = 1, timeout: float = 120) -> tuple[bool, float]:
    log = tmp_path / "editor.log"
    log.write_text(BUILD + "\n", encoding="utf-8")  # already in the log before the watch: must be ignored
    r = Replay(log, timed, cores)
    idle = watch(log, r.cpu, r.clock, r.sleep, quiet=20, max_cores=1, timeout=timeout, sample=sample)
    return idle, r.t


def from_saved_log(name: str) -> list[tuple[float, str]]:
    """A real log slice, timed from its first line (the level load) by the log's own stamps."""
    lines = (FIXTURES / name).read_text(encoding="utf-8").splitlines()
    t0 = stamp(lines[0])
    return [(stamp(line) - t0, line) for line in lines[1:]]


def test_replay_playcheck_pie_after_3_s_is_held(tmp_path: Path) -> None:
    # Session 39a4fe12: L_PlayCheck loaded at 07:29:54.5, PIE asked for 2.9 s later, builds until 07:30:02.65.
    # The log has no CPU record, so CPU is held low: only the log decides.
    timed = from_saved_log("log_playcheck_pie_3s.log")
    pie = next(t for t, line in timed if "LogPlayLevel" in line)
    idle, t = run(tmp_path, timed)
    assert idle
    assert pie < 3 < t
    assert t == 29  # last build line 8.13 s after load, plus 20 s quiet, first 1 s sample after


def test_replay_patchcompare_load(tmp_path: Path) -> None:
    # L_PatchCompare loaded at 04:30:47.3, builds until 04:30:55.2 (7.9 s).
    idle, t = run(tmp_path, from_saved_log("log_patchcompare_load.log"))
    assert idle and t == 28


def test_replay_warnings_do_not_hold_the_wait(tmp_path: Path) -> None:
    idle, t = run(tmp_path, [(1.0, line) for line in NOT_BUILDS])
    assert idle and t == 20


def test_replay_busy_cpu_with_no_log_lines_times_out(tmp_path: Path) -> None:
    idle, _ = run(tmp_path, [], cores=6.0, timeout=60)
    assert not idle


@pytest.mark.skipif(not SAVED_LOGS.is_dir(), reason="no Saved/Logs on this machine")
def test_every_mesh_terrain_log_kind_is_classed_on_purpose() -> None:
    unclassed = {
        line[30:150]
        for log in SAVED_LOGS.glob("*.log")
        for line in log.read_text(encoding="utf-8", errors="replace").splitlines()
        if "LogMegaMeshEditor: " in line and not BUILD_LINE.search(line) and not NOT_BUILD_KINDS.search(line)
    }
    assert not unclassed, f"class these as build or not-build in wait_idle.BUILD_LINE or this file's NOT_BUILD_KINDS: {sorted(unclassed)[:5]}"
