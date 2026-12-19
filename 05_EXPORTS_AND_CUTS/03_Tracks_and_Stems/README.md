# The Jazz Donkeys — Tracks & Untouched Raw Stems

Canonical per-track folders for **donkeysLiveAtTheHallOct2026** (16 Jazz Donkeys tracks across Set 1 & Set 2).

Each folder contains:
- `<Track>.mp4` — latest promoted track video *(Git LFS pointer alias — 0 extra storage)*
- `<Track>.wav` & `<Track>.mp3` — mastered stereo audio *(Git LFS pointer aliases — 0 extra storage)*
- `thumbnail.jpg` — track poster frame
- `track_info.json` — set/pass ID, exact timecodes, video source job ID, and raw source OID map
- `stems/` — **untouched 48 kHz / 24-bit mono raw PCM WAVs** sliced bit-exactly from the original Logic Pro session files (**zero** EQ, compression, gain trim, fades, or FX). Active dry instrument channels only (10 ch Set 1, 12 ch Set 2; silent channels and board FX returns omitted).

> **Video Source:** `job_qouGEVWYuL_track_videos` (future `autoMagicTube` runs can promote newer `.mp4` pointers here without re-slicing stems.)
>
> **Verified Sync Spot-Checks:** Set 1 Track 01 (`delta=0 samples`, `lag=+0.00 ms`), Set 2 Track 01 (`delta=0 samples`, `lag=+3.00 ms`).

## Quick Start — Pull Just One Track's Stems
```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/gitstudiorepos/donkeysliveatthehalloct2026.git
cd donkeysliveatthehalloct2026
git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/06_Autumn_Leaves/stems/**"
```

## All 16 Tracks
| Track Folder | Set | Duration | Stems | Stem Size | Pull Stems Command |
| :--- | :--- | ---: | :--- | ---: | :--- |
| [01_Intro_and_Milestones](./01_Intro_and_Milestones/) | The Jazz Donkeys — Set 1 | 03:46 | 10 dry WAVs | 310 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/01_Intro_and_Milestones/stems/**"` |
| [02_Four](./02_Four/) | The Jazz Donkeys — Set 1 | 03:05 | 10 dry WAVs | 254 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/02_Four/stems/**"` |
| [03_Donkification](./03_Donkification/) | The Jazz Donkeys — Set 1 | 02:51 | 10 dry WAVs | 235 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/03_Donkification/stems/**"` |
| [04_A_Night_in_Tunisia](./04_A_Night_in_Tunisia/) | The Jazz Donkeys — Set 1 | 04:18 | 10 dry WAVs | 354 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/04_A_Night_in_Tunisia/stems/**"` |
| [05_Yardbird_Suite](./05_Yardbird_Suite/) | The Jazz Donkeys — Set 1 | 04:06 | 10 dry WAVs | 338 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/05_Yardbird_Suite/stems/**"` |
| [06_Autumn_Leaves](./06_Autumn_Leaves/) | The Jazz Donkeys — Set 1 | 05:52 | 10 dry WAVs | 483 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/06_Autumn_Leaves/stems/**"` |
| [07_Miss_Magic](./07_Miss_Magic/) | The Jazz Donkeys — Set 1 | 02:30 | 10 dry WAVs | 206 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/07_Miss_Magic/stems/**"` |
| [08_Take_Five](./08_Take_Five/) | The Jazz Donkeys — Set 1 | 08:29 | 10 dry WAVs | 699 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/08_Take_Five/stems/**"` |
| [09_Set2_01_Strange_Donkey](./09_Set2_01_Strange_Donkey/) | The Jazz Donkeys — Set 2 | 04:38 | 12 dry WAVs | 458 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/09_Set2_01_Strange_Donkey/stems/**"` |
| [10_Set2_02_Chameleon](./10_Set2_02_Chameleon/) | The Jazz Donkeys — Set 2 | 03:38 | 12 dry WAVs | 359 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/10_Set2_02_Chameleon/stems/**"` |
| [11_Set2_03_Where_Pathways_Meet](./11_Set2_03_Where_Pathways_Meet/) | The Jazz Donkeys — Set 2 | 03:16 | 12 dry WAVs | 323 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/11_Set2_03_Where_Pathways_Meet/stems/**"` |
| [12_Set2_04_Ududududud](./12_Set2_04_Ududududud/) | The Jazz Donkeys — Set 2 | 03:29 | 12 dry WAVs | 344 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/12_Set2_04_Ududududud/stems/**"` |
| [13_Set2_05_Watermelon_Man](./13_Set2_05_Watermelon_Man/) | The Jazz Donkeys — Set 2 | 03:05 | 12 dry WAVs | 305 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/13_Set2_05_Watermelon_Man/stems/**"` |
| [14_Set2_06_Fully_Donkified](./14_Set2_06_Fully_Donkified/) | The Jazz Donkeys — Set 2 | 02:32 | 12 dry WAVs | 250 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/14_Set2_06_Fully_Donkified/stems/**"` |
| [15_Set2_07_Mr_PC](./15_Set2_07_Mr_PC/) | The Jazz Donkeys — Set 2 | 03:10 | 12 dry WAVs | 313 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/15_Set2_07_Mr_PC/stems/**"` |
| [16_Set2_08_All_of_Me](./16_Set2_08_All_of_Me/) | The Jazz Donkeys — Set 2 | 03:55 | 12 dry WAVs | 387 MB | `git lfs pull --include="05_EXPORTS_AND_CUTS/03_Tracks_and_Stems/16_Set2_08_All_of_Me/stems/**"` |
