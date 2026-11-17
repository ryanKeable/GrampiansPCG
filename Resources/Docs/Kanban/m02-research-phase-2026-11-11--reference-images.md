---
id: "m02-research-phase-2026-11-11--reference-images"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vj"
---
# Grampians reference images

Blocked by: none

Collect reference images of the Grampians landscape, its biomes and its rock surfaces, so the author can compare the Patch's Review shots against real photos (Scope: "compares the Review shots against photos in `Resources/References`"). Also pull still frames from the two OzGeology videos where they show something useful.

Images go in `Resources/References/`, grouped `landscape/`, `biomes/`, `rock-surfaces/`, `video-frames/`. A single `Resources/References/INDEX.md` lists every image.

## Scope

- **Landscape:** ridges and escarpments, hogbacks, balconies/cliff ledges, valley floors, plateaus, views at roughly 4 km scale.
- **Biomes:** the main EVCs from the topography/biomes card (heathland, dry forest, woodland, riparian, wetland, etc.), at ground level.
- **Rock surfaces:** one set per rock kind in the geology card's rock table (quartz sandstone, siltstone, shale, granite/granodiorite), plus ripples, mud cracks, burrows, joints, bedding stripes, weathering rinds, quartz veins.
- **Video frames:** from V1 (`42Vnu6BAE90`) and V2 (`pwMcAlhPivI`), using the transcripts' timestamps to find shots of rock, landforms and field sites. Skip the sponsor advert (V2 5:30-7:00) and thanks screens.

## Licence rule (author, 2026-11-13)

- **Open-licence first:** Wikimedia Commons, Geoscience Australia, Victorian government/DataVic, Parks Victoria if licence allows, Flickr/others under CC. Prefer CC0, CC BY, CC BY-SA.
- **Private reference only is allowed** for non-open images, including video frames. They sit in the same folders but are marked `study-only` in INDEX.md and are never shipped, never used in a texture, and never cited by a generation rule.
- Every image gets an INDEX.md row: file, what it shows, subject (landscape/EVC/rock kind), source URL, author, licence, `open` or `study-only`, and for video frames the video ID and timestamp.
- Do not guess a licence. Unknown licence = `study-only` and noted `unverified`.
- CC BY attribution text is kept in INDEX.md so it can ship in the app later.
- Do not commit video files. Frames only, and only the ones kept.

## Video frames: how

- `yt-dlp` is installed (WinGet). `ffmpeg` is not on PATH; install it or use a Python frame grabber, and say which (an install needs the author's OK: ask first).
- Download each video to the scratchpad (not the repo), extract frames at the timestamps picked from the transcripts, view them, keep the useful ones, delete the video and the rest.
- If a video can't be downloaded or frames can't be extracted, say so and list the timestamps instead (the picture is then a pointer, not a file).

## Test & pass requirements

1. **Index.** Check: `Resources/References/INDEX.md` exists and has a row for every image file, with all columns filled. Expected: no image without a row; no row without a file.
2. **Landscape coverage.** Check: at least 3 images each for ridges/escarpments, valley or plateau, and a wide view. Expected: present, each tagged `open` or `study-only`.
3. **Biome coverage.** Check: at least 1 image per EVC named in the topography/biomes card's table. Expected: present, or the gap listed as a placeholder.
4. **Rock coverage.** Check: at least 1 image per rock kind in the geology card's rock table, and at least 1 each of ripples, mud cracks, joints/bedding and a quartz vein if findable. Expected: present, or gap listed.
5. **Video frames.** Check: frames from V1 and V2 exist with video ID and timestamp in INDEX.md, or the failure and a timestamp list are reported. Expected: one or the other.
6. **Licences.** Check: every row has a source URL and licence; none guessed. Expected: unknown = `study-only` + `unverified`.
7. **Hygiene.** Check: no video files in the repo; images are web-size (long edge ~2000 px or less); total folder size reported. Expected: pass.
8. **Open questions.** Check: gaps listed as placeholders. Expected: none guessed.

**Style (author, 2026-11-13).** INDEX.md is a plain table with a short plain-language summary of about 10 lines at the top (what we collected, what's missing). No jargon without a one-clause definition. Do not judge look and feel; that is the author's call.

## Build notes

**Done 2026-11-13.** `Resources/References/INDEX.md` plus 76 images: `landscape/` 23, `biomes/` 12, `rock-surfaces/` 13, `video-frames/` 28 (V1 17, V2 11). 48 are open (Wikimedia Commons: CC BY, CC BY-SA, public domain), 28 are study-only video frames. Total 35 MB, longest edge 2000 px, git LFS covers `*.jpg`.

**Tools.** ffmpeg was already installed by WinGet (as `yt-dlp.FFmpeg`), just not on PATH, so I called it by full path. No install and no Python frame grabber was needed. Videos went to the scratchpad at 720p and were deleted afterwards; no video files are in the repo.

**Checks run and output.**
- Req 1: a script compared files to INDEX rows. Output: 76 files, 76 rows, none without a row, none without a file, no empty cells.
- Req 2: landscape has 9 ridge/escarpment, 6 valley/plateau, 8 wide-view open images. Pass. No confirmed hogback (gap).
- Req 3: 8 of 19 EVCs have a nearest photo, all unconfirmed; 11 listed as gaps. Pass as "present or gap listed".
- Req 4: Grampians quartz sandstone has open photos. Ripples, mud cracks, burrows, quartz vein, granodiorite and shale have open analogue photos from elsewhere, labelled so. Red siltstone, conglomerate, andesite, basalt and sand have nothing (gaps). Partial.
- Req 5: V1 and V2 frames exist, each with video ID and timestamp. Pass.
- Req 6: every row has a source URL and licence. Commons licences are as Commons states them (read from the Commons API); I did not check Commons' licence-review status. Video frames are `study-only` with licence `unverified`.
- Req 7: no video files; longest edge 2000 px; folder 35 MB. Pass.
- Req 8: gaps are listed in INDEX.md, none guessed.

**Not verified.**
- I did not view the 48 open photos. A harness limit stops image reads after 15 per session, and a haiku subagent hit the same limit. Their "What it shows" is the Commons caption or title, so a photo may not match its caption. The author should look through them.
- I saw the video frames only as 160 px contact sheets, so their descriptions are rough, and a few subjects are marked "not confirmed".
- EVC "nearest" matches are my guesses from captions; no source labels any photo with an EVC.
- Commons search is rate-limited (HTTP 429), so coverage is what I could reach, not exhaustive. Parks Victoria, VicFlora, DataVic, Flickr and Geoscience Australia were not searched.

Left `ready-to-test`: the author's call on whether the images suit the project. Not committed.

Feeds the reference-images requirement (4) of the [rock materials card](m02-research-phase-2026-11-11--rock-materials-surface.md), the Review-shot comparison in M03+, and the biome look in M06.
