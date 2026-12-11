# Job 1: what this session loaded (2026-12-08)

Session `3ec33dba-…`, started as `CLAUDE_CONFIG_DIR=C:\claude-clean` in `C:\clean-review`. Checked from inside the session: environment variables, the config folder, the folders above the working folder, and what reached the model's context. The session can't run `/memory`, `/hooks`, `/plugin` or `/mcp` itself. The author should run those four and paste their output to confirm this list.

**Verdict: none of the project's or the user's global harness loaded.** Four things still came in from outside the material. Only item 1 below is a real leak.

| Element | Loaded? | Evidence |
|---|---|---|
| CLAUDE.md (global, project, parents) | **No** | No CLAUDE.md in `C:\`, `C:\clean-review` or `material\`. `C:\claude-clean` has none. No CLAUDE.md text reached the context |
| Memory (`/memory`) | **No** | `C:\claude-clean\projects\C--clean-review\memory\` is empty; no MEMORY.md loaded. This session wrote none |
| Hooks (`/hooks`) | **No** (as far as the session can see) | `C:\claude-clean\settings.json` holds only `{"theme":"auto"}`. No hook output appeared on any tool call. No managed policy in `C:\ProgramData\ClaudeCode` |
| Output style | Default | No output-style text in the context. The harness's `Explanatory` style is absent |
| Plugins (`/plugin`) | **None installed** | `C:\claude-clean\plugins\` holds only the official marketplace list. No ponytail, no mattpocock-skills, no Unreal plugin, no SessionStart injection |
| Skills listing | Built-in only | dataviz, update-config, keybindings-help, code-review, simplify, fewer-permission-prompts, loop, schedule, claude-api, workflow-authoring, claude-in-chrome, run, plugin-authoring, init, security-review. None of the ~30 global or project skills |
| MCP servers (`/mcp`) | **Account-level only** | claude-artifacts, claude.ai Claude Docs, Gmail, Google Drive, Sheets, Docs, Slides, Figma, Hugging Face, Spotify, tldraw; `ide` (VS Code). None of `unreal` or `gitnexus`. `.claude.json` has empty `mcpServers` for this folder |
| Permission mode | Auto mode | Comes from the CLI or account defaults, not a settings file (the harness also sets `defaultMode: auto`) |
| Effort | `CLAUDE_EFFORT=medium` (env) | Comes from the launch environment |

## Still came in from outside the material

1. **IDE selection from the global harness: a leak.** The VS Code link (`CLAUDE_VSCODE_WINDOW`) sent a selected line from `C:\Users\minion\.claude\plans\enforce-not-prose-2026-12-08.md`. That is session 07's **withdrawn** plan (`peer-inputs-07.md` §2.5: "don't use it"). The line was about where a plans folder lives. This review didn't use it. **Fix:** start the clean session from a plain terminal, not the VS Code terminal, or close files from `~/.claude` first.
2. **The user's account email**, attached automatically by Claude Code. It's not harness and wasn't used.
3. **claude.ai connectors** (Gmail, Drive and others) load from the account. The global harness turns them off (`disableClaudeAiConnectors: true`), so this session has *more* tools than the harness, not fewer. They aren't rules, but they are a difference between the two setups. None was used.
4. **Claude Code's own system prompt**, such as its built-in style and conduct guidance. It can't be removed (`--bare` would need an API key, ticket 01 option b). It isn't the author's harness.

Not checked: whether `C:\claude-clean` stays clean after this session. Claude Code writes `history.jsonl`, `sessions\` and so on there, but no rules.
