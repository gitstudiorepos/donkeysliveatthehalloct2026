# autoMagicTube Audio Processing Report — Live At The Hall (Oct 17, 2026)

- **Generated:** `2026-12-07 18:14 AEDT`
- **Read-Only Source Multitracks:** `/Volumes/PeteSSD/donkeys/donkeysliveatthehalloct2026/01_AUDIO_PRODUCTION/02_Logic_Pro_Sessions/LiveAtTheHallOct172026/Audio Files`
- **Output Root:** `/Volumes/PeteSSD/donkeys/donkeysliveatthehalloct2026/02_AUDIO_MIX_BOUNCES/autoMagicTube`
- **Non-Destructive Guarantee:** All raw Logic Pro session WAVs in `01_AUDIO_PRODUCTION/` remain 100% untouched. All outputs (`48 kHz / 24-bit PCM WAV`, lossless `FLAC`, `192 kbps` ID3v2.3 `MP3`, `-14.0 LUFS` / `-1.5 dBTP` master) live exclusively inside `/Volumes/PeteSSD/donkeys/donkeysliveatthehalloct2026/02_AUDIO_MIX_BOUNCES/autoMagicTube`.

## Rendered Sets Overview
| Band / Set | Pass ID | Output Folder | Duration | Channels | Songs | Measured Master (RMS / Peak) | Links |
| :--- | :--- | :--- | ---: | :--- | ---: | :--- | :--- |
| **The Rock Pigeons** | `pass_07` | `01_The_Rock_Pigeons/` | 21.1 min | 10 active (2 silent omitted) | 2 | `-18.23 dBFS` / `-1.62 dBFS` (pre `-11.02 LUFS`) | [WAV](./01_The_Rock_Pigeons/01_Final_Master/01_The_Rock_Pigeons_Mastered_Soundtrack.wav) · [MP3](./01_The_Rock_Pigeons/01_Final_Master/01_The_Rock_Pigeons_Mastered_Soundtrack.mp3) · [Report](./01_The_Rock_Pigeons/mix_report.md) |
| **The Jazz Donkeys — Set 1** | `pass_09` | `02_The_Jazz_Donkeys_Set_1/` | 37.3 min | 10 active (2 silent omitted) | 8 | `-18.15 dBFS` / `-1.46 dBFS` (pre `-10.64 LUFS`) | [WAV](./02_The_Jazz_Donkeys_Set_1/01_Final_Master/02_The_Jazz_Donkeys_Set_1_Mastered_Soundtrack.wav) · [MP3](./02_The_Jazz_Donkeys_Set_1/01_Final_Master/02_The_Jazz_Donkeys_Set_1_Mastered_Soundtrack.mp3) · [Report](./02_The_Jazz_Donkeys_Set_1/mix_report.md) |
| **The Jazz Donkeys — Set 2** | `pass_10` | `03_The_Jazz_Donkeys_Set_2/` | 32.2 min | 12 active (0 silent omitted) | 8 | `-18.15 dBFS` / `-1.42 dBFS` (pre `-10.50 LUFS`) | [WAV](./03_The_Jazz_Donkeys_Set_2/01_Final_Master/03_The_Jazz_Donkeys_Set_2_Mastered_Soundtrack.wav) · [MP3](./03_The_Jazz_Donkeys_Set_2/01_Final_Master/03_The_Jazz_Donkeys_Set_2_Mastered_Soundtrack.mp3) · [Report](./03_The_Jazz_Donkeys_Set_2/mix_report.md) |

## Pass Discovery & Raw Source File Mapping
Logic recorded multiple distinct passes into the same `Audio Files/` directory, including a short soundcheck kick take (`Kick #01.wav`) that shifted subsequent `Kick` filenames by `+1` relative to the other 11 mics, plus two mono `FX Submix L` return files per pass. `discover_multitrack_passes(...)` groups simultaneous recordings by **exact byte size (±64 KB tolerance)** rather than naive `#NN` suffix matching:
- **`pass_07` (`01_The_Rock_Pigeons`, 21.1 min):** 11 channels `#07` + `Kick #08.wav` + `FX Submix L #13.wav` / `#14.wav`
- **`pass_09` (`02_The_Jazz_Donkeys_Set_1`, 37.3 min):** 11 channels `#09` + `Kick #10.wav` + `FX Submix L #17.wav` / `#18.wav`
- **`pass_10` (`03_The_Jazz_Donkeys_Set_2`, 32.2 min):** 11 channels `#10` + `Kick #11.wav` + `FX Submix L #19.wav` / `#20.wav`

### Excluded Orphan / Helper Files
- `Kick - Comp A.wav` (235.5 MB) — excluded non-14ch/temp file
- `Kick #01.wav` (97.8 MB) — excluded non-14ch/temp file

## Complete DSP Mixing & Mastering Signal Chain
Every set passes through a deterministic, recipe-driven pipeline (`mix_recipe.json` per set):
1. **Acoustic Profiling & Phase Check:** Streams each raw channel in 1s blocks to measure active RMS (70th percentile above `-52 dBFS`), noise floor (15th percentile), peak, silence %, and 8-band spectral distribution; checks zero-lag phase correlation on `OH L/R`, `Kick/SNR`, `PNO L/R`, `KEYS L/R`, and `FX Submix L/R`.
2. **Adaptive Gain Staging & Stereo-Pair Balance:** Computes `input_trim_db` toward each instrument's target headroom (`[-10, +20] dB`), matching active stereo pairs (`OH R -> OH L`, `PNO R -> PNO L`, `KEYS R -> KEYS L`) to eliminate asymmetric mic levels (e.g. `OH R` ~10.5 dB quieter than `OH L`).
3. **Channel Console Strip:** Noise gate (`trimmed_floor + 4 dB` on Kick, Snare, Horns), instrument HPF/LPF, tailored subtractive/additive EQ, instrument-tuned `pedalboard` compression, safety `-1.5 dB` limiter, and smooth 3s box-averaged soloist auto-riding (`+2.2 dB` on active horn/keys solos).
4. **Bass Clarity Chain ("Flavor B — Warm Woody Punch"):**
   - Pre-EQ: `40 Hz` HPF, `+3.2 dB @ 60 Hz` low shelf, `-2.0 dB @ 98 Hz`, `-5.5 dB @ 135 Hz` de-boom cut, `+3.5 dB @ 900 Hz` finger/wood bark, `+2.5 dB @ 1800 Hz` neck articulation, `4.8 kHz` LPF.
   - Zero-phase 4th-order Butterworth crossover at `180 Hz`: `<180 Hz` tightly leveled (`4:1 @ -22 dB`, `20 ms` attack), `>=180 Hz` transient-preserving (`2:1 @ -22 dB`, `35 ms` attack).
   - Parallel asymmetric warm tube harmonic exciter (`drive 2.5`, `22%` blend, bandpass `280–3200 Hz`) restoring upper-harmonic definition.
5. **Cross-Track Anti-Masking EQ & Stereo Staging (`auto_separate_mix_eq`):**
   - `Kick` carved `-1.8 dB @ 110 Hz` (`Q 1.6`) so Bass fundamental sits cleanly underneath.
   - `PNO L/R` & `KEYS L/R` carved `-2.0 dB @ 1650 Hz` (`Q 0.9`) to open a midrange pocket for Horns, with widened stereo (`PNO ±0.62`, `KEYS ±0.52`).
   - Multi-horn stereo stage fanned (`TRUMP -0.38`, `CLARI -0.15`, `TROM +0.38`).
6. **Send-Style Hall Reverb Aux Bus:** `HPF 280 Hz -> LPF 7.5 kHz -> Hall Reverb (room 0.55, damping 0.55, width 0.85, -6.0 dB return)`. `Kick` and `BASS` have `0%` send. Console `FX Submix L/R` channels are muted in the master bus to avoid double reverb while still exported in `02_Processed_Tracks/`.
7. **Adaptive Auto-Mastering (`warm_live_jazz`) & Two-Pass Loudnorm:**
   - Analyzes 9-octave stereo spectrum (`31 Hz–16 kHz`) and applies smooth wide-Q corrective EQ (clamped `±3.5 dB`).
   - Mid/Side shaping: mono-locks Side `<120 Hz` for tight club low end, adaptively boosts Side `>250 Hz` toward `-8.0 dB` (`+1.5 dB @ 5 kHz` air shelf) for width without losing center weight.
   - Zero-phase 3-band multiband master glue (`<160 Hz`, `160–2500 Hz`, `>2500 Hz`) -> true-peak `Limiter (-1.5 dB)` -> two-pass linear FFmpeg `loudnorm` (`-14.0 LUFS` integrated / `-1.5 dBTP`).

---

## Set Detail — The Rock Pigeons (`pass_07` -> `01_The_Rock_Pigeons/`)

- **Folder:** `./01_The_Rock_Pigeons/`
- **Deliverables:** `01_Final_Master/01_The_Rock_Pigeons_Mastered_Soundtrack.wav` + `.flac` + `.mp3` · `Songs/` (2 WAVs) · `Songs_MP3/` (2 MP3s) · `02_Processed_Tracks/` (13 WAVs) · `03_Grouped_Stems/` (5 WAVs) · [mix_recipe.json](./01_The_Rock_Pigeons/mix_recipe.json) · [mix_report.md](./01_The_Rock_Pigeons/mix_report.md)
- **Omitted Silent Tracks (100% silent at `-69` to `-75 dBFS`, skipped from `02_Processed_Tracks/`):** `KEYS L`, `KEYS R`


### Phase & Polarity Checks
- `OH L/OH R`: correlation `-0.0859` -> `in-phase`
- `Kick/SNR`: correlation `-0.0062` -> `in-phase`
- `PNO L/PNO R`: correlation `0.1867` -> `in-phase`
- `KEYS L/KEYS R`: correlation `0.2431` -> `in-phase`
- `FX Submix L/FX Submix R`: correlation `0.9977` -> `in-phase`

### Console Strip & Channel Mapping
| Channel | Raw Source File | Role | State | Raw ActRMS | Raw Peak | Trim / Fader | Pan | Pol | Gate | HPF/LPF & EQ | Comp | Verb Send |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `BASS` | `BASS #07.wav` | `bass` | ACTIVE | -32.04 dB | -12.96 dB | +13.0 / +1.0 dB | +0.00 | norm | off | HPF 40Hz; LPF 4800Hz; low_shelf@60(+3.2dB), peak@98(-2.0dB), peak@135(-5.5dB), peak@900(+3.5dB), peak@1800(+2.5dB); Split<180Hz + TubeHarm(22%) | 3.0:1@-19 | 0% |
| `CLARI` | `CLARI #07.wav` | `clarinet` | ACTIVE | -31.69 dB | -5.46 dB | +11.7 / +0.8 dB | -0.15 | norm | on@-32.0dB | HPF 130Hz; LPF 14500Hz; peak@300(-1.2dB), peak@1800(-2.0dB), high_shelf@8500(+1.5dB), peak@320(-1.2dB) | 2.2:1@-18 | 22% |
| `FX Submix L` | `FX Submix L #13.wav` | `fx_return_l` | MUTED (exported track) | -35.28 dB | -0.0 dB | +7.3 / -10.0 dB | -0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `FX Submix R` | `FX Submix L #14.wav` | `fx_return_r` | MUTED (exported track) | -32.8 dB | -0.0 dB | +4.8 / -10.0 dB | +0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `KEYS L` | `KEYS L #07.wav` | `silent_unused` | MUTED (silent/omitted) | -74.83 dB | -48.17 dB | +0.0 / -0.5 dB | -0.40 | norm | off | HPF 60Hz; peak@280(-1.5dB) | 2.0:1@-18 | 10% |
| `KEYS R` | `KEYS R #07.wav` | `silent_unused` | MUTED (silent/omitted) | -72.52 dB | -56.39 dB | +0.0 / -0.5 dB | +0.40 | norm | off | HPF 60Hz; peak@280(-1.5dB) | 2.0:1@-18 | 10% |
| `Kick` | `Kick #08.wav` | `kick` | ACTIVE | -30.96 dB | -3.2 dB | +12.0 / +1.0 dB | +0.00 | norm | on@-50.7dB | HPF 32Hz; LPF 8500Hz; low_shelf@65(+2.5dB), peak@300(-3.0dB), peak@3500(+2.0dB), peak@110(-1.8dB) | 3.2:1@-18 | 0% |
| `OH L` | `OH L #07.wav` | `overheads_l` | ACTIVE | -38.18 dB | -4.83 dB | +16.2 / -1.0 dB | -0.70 | norm | off | HPF 150Hz; peak@380(-1.5dB), peak@4200(-1.5dB), high_shelf@10000(+1.5dB), peak@320(-1.2dB) | 1.8:1@-20 | 10% |
| `OH R` | `OH R #07.wav` | `overheads_r` | ACTIVE | -44.52 dB | -16.88 dB | +20.0 / -1.0 dB | +0.70 | norm | off | HPF 150Hz; peak@380(-1.5dB), peak@4200(-1.5dB), high_shelf@10000(+1.5dB), peak@320(-1.2dB) | 1.8:1@-20 | 10% |
| `PNO L` | `PNO L #07.wav` | `piano_l` | ACTIVE | -34.89 dB | -13.96 dB | +13.9 / +0.0 dB | -0.62 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6000(+1.5dB), peak@320(-1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `PNO R` | `PNO R #07.wav` | `piano_r` | ACTIVE | -31.23 dB | -11.79 dB | +10.2 / +0.0 dB | +0.62 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6000(+1.5dB), peak@320(-1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `SNR` | `SNR #07.wav` | `snare` | ACTIVE | -35.89 dB | -6.93 dB | +15.9 / +0.5 dB | +0.05 | norm | on@-50.2dB | HPF 90Hz; LPF 12000Hz; peak@200(+1.5dB), peak@550(-2.0dB), peak@4000(+2.5dB), peak@320(-1.2dB) | 2.8:1@-18 | 12% |
| `TROM` | `TROM #07.wav` | `trombone` | ACTIVE | -40.41 dB | -15.86 dB | +20.0 / +0.8 dB | +0.38 | norm | on@-33.5dB | HPF 95Hz; LPF 13000Hz; peak@220(+1.5dB), peak@1400(-1.5dB), high_shelf@5500(+1.2dB), peak@320(-1.2dB) | 2.2:1@-18 | 22% |
| `TRUMP` | `TRUMP #07.wav` | `trumpet` | ACTIVE | -42.35 dB | -16.08 dB | +20.0 / +0.8 dB | -0.38 | norm | on@-35.2dB | HPF 120Hz; LPF 15000Hz; peak@320(-1.0dB), peak@2400(-2.0dB), high_shelf@9000(+1.5dB) | 2.3:1@-18 | 22% |

### Auto-Mastering & Spectral Shaping
- **Profile:** `warm_live_jazz`
- **Corrective Mastering EQ:** low_shelf@90Hz(+3.5dB), peak@380Hz(-2.8dB), peak@2800Hz(+3.1dB), high_shelf@6500Hz(+3.5dB)
- **Mid/Side Processing:** Mono-locked `< 120.0 Hz` (`low S-M`: `-16.81 -> -21.68 dB`); Side boost `+0.0 dB` + air shelf (`+1.5 dB @ 5 kHz`, `>250 Hz S-M`: `-7.27 -> -8.14 dB`)
- **Final Output:** `48000 Hz / 24-bit`, RMS `-18.23 dBFS`, Peak `-1.62 dBFS` (pre-loudnorm `-11.02 LUFS` / `2.32 dBTP`)

| Octave Band | Pre-Master Rel dB | Post-Master Rel dB | Target (`warm_live_jazz`) |
| :--- | ---: | ---: | ---: |
| `sub_31_63` | -14.84 dB | -14.12 dB | -8.00 dB |
| `low_63_125` | -8.47 dB | -6.17 dB | -1.50 dB |
| `lomid_125_250` | -1.28 dB | -1.47 dB | -0.50 dB |
| `mud_250_500` | +2.46 dB | +0.29 dB | -1.50 dB |
| `mid_500_1k` | +2.26 dB | +1.22 dB | +0.00 dB |
| `upmid_1k_2k` | -2.26 dB | -1.22 dB | -0.50 dB |
| `pres_2k_4k` | -8.14 dB | -4.18 dB | -3.00 dB |
| `bril_4k_8k` | -13.95 dB | -10.49 dB | -5.50 dB |
| `air_8k_16k` | -18.10 dB | -14.08 dB | -8.50 dB |

### Auto-Detected Song Splits
| # | File (`01_Final_Master/Songs/`) | Start | End | Duration |
| :--- | :--- | ---: | ---: | ---: |
| `01` | `01_The_Rock_Pigeons_Track_01.wav` | `00:00` | `09:55` | 9.9 min |
| `02` | `01_The_Rock_Pigeons_Track_02.wav` | `10:01` | `21:04` | 11.1 min |
---

## Set Detail — The Jazz Donkeys — Set 1 (`pass_09` -> `02_The_Jazz_Donkeys_Set_1/`)

- **Folder:** `./02_The_Jazz_Donkeys_Set_1/`
- **Deliverables:** `01_Final_Master/02_The_Jazz_Donkeys_Set_1_Mastered_Soundtrack.wav` + `.flac` + `.mp3` · `Songs/` (8 WAVs) · `Songs_MP3/` (8 MP3s) · `02_Processed_Tracks/` (13 WAVs) · `03_Grouped_Stems/` (5 WAVs) · [mix_recipe.json](./02_The_Jazz_Donkeys_Set_1/mix_recipe.json) · [mix_report.md](./02_The_Jazz_Donkeys_Set_1/mix_report.md)
- **Omitted Silent Tracks (100% silent at `-69` to `-75 dBFS`, skipped from `02_Processed_Tracks/`):** `KEYS L`, `KEYS R`


### Phase & Polarity Checks
- `OH L/OH R`: correlation `-0.0685` -> `in-phase`
- `Kick/SNR`: correlation `-0.0678` -> `in-phase`
- `PNO L/PNO R`: correlation `0.3866` -> `in-phase`
- `KEYS L/KEYS R`: correlation `0.2808` -> `in-phase`
- `FX Submix L/FX Submix R`: correlation `0.9999` -> `in-phase`

### Console Strip & Channel Mapping
| Channel | Raw Source File | Role | State | Raw ActRMS | Raw Peak | Trim / Fader | Pan | Pol | Gate | HPF/LPF & EQ | Comp | Verb Send |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `BASS` | `BASS #09.wav` | `bass` | ACTIVE | -30.62 dB | -13.09 dB | +11.6 / +1.0 dB | +0.00 | norm | off | HPF 40Hz; LPF 4800Hz; low_shelf@60(+3.2dB), peak@98(-2.0dB), peak@135(-5.5dB), peak@900(+3.5dB), peak@1800(+2.5dB); Split<180Hz + TubeHarm(22%) | 3.0:1@-19 | 0% |
| `CLARI` | `CLARI #09.wav` | `clarinet` | ACTIVE | -26.33 dB | -0.0 dB | +6.3 / +0.8 dB | -0.15 | norm | on@-36.5dB | HPF 130Hz; LPF 14500Hz; peak@300(-1.2dB), peak@1800(-2.0dB), high_shelf@8500(+1.5dB) | 2.2:1@-18 | 22% |
| `FX Submix L` | `FX Submix L #17.wav` | `fx_return_l` | MUTED (exported track) | -43.7 dB | -5.75 dB | +15.7 / -10.0 dB | -0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `FX Submix R` | `FX Submix L #18.wav` | `fx_return_r` | MUTED (exported track) | -42.18 dB | -3.16 dB | +14.2 / -10.0 dB | +0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `KEYS L` | `KEYS L #09.wav` | `silent_unused` | MUTED (silent/omitted) | -68.9 dB | -33.21 dB | +0.0 / -0.5 dB | -0.40 | norm | off | HPF 60Hz; peak@280(-1.5dB) | 2.0:1@-18 | 10% |
| `KEYS R` | `KEYS R #09.wav` | `silent_unused` | MUTED (silent/omitted) | -71.31 dB | -41.21 dB | +0.0 / -0.5 dB | +0.40 | norm | off | HPF 60Hz; peak@280(-1.5dB) | 2.0:1@-18 | 10% |
| `Kick` | `Kick #10.wav` | `kick` | ACTIVE | -31.92 dB | -0.0 dB | +12.9 / +1.0 dB | +0.00 | norm | on@-42.5dB | HPF 32Hz; LPF 8500Hz; low_shelf@65(+2.5dB), peak@300(-3.0dB), peak@3500(+2.0dB), peak@110(-1.8dB) | 3.2:1@-18 | 0% |
| `OH L` | `OH L #09.wav` | `overheads_l` | ACTIVE | -36.99 dB | -2.97 dB | +15.0 / -1.0 dB | -0.70 | norm | off | HPF 150Hz; peak@380(-1.5dB), peak@4200(-1.5dB), high_shelf@10000(+1.5dB), peak@320(-1.2dB) | 1.8:1@-20 | 10% |
| `OH R` | `OH R #09.wav` | `overheads_r` | ACTIVE | -45.97 dB | -13.25 dB | +20.0 / -1.0 dB | +0.70 | norm | off | HPF 150Hz; peak@380(-1.5dB), peak@4200(-1.5dB), high_shelf@10000(+1.5dB), peak@320(-1.2dB) | 1.8:1@-20 | 10% |
| `PNO L` | `PNO L #09.wav` | `piano_l` | ACTIVE | -37.93 dB | -14.67 dB | +16.9 / +0.0 dB | -0.62 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6000(+1.5dB), peak@320(-1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `PNO R` | `PNO R #09.wav` | `piano_r` | ACTIVE | -33.8 dB | -9.92 dB | +12.8 / +0.0 dB | +0.62 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6000(+1.5dB), peak@320(-1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `SNR` | `SNR #09.wav` | `snare` | ACTIVE | -38.93 dB | -0.34 dB | +18.9 / +0.5 dB | +0.05 | norm | on@-44.4dB | HPF 90Hz; LPF 12000Hz; peak@200(+1.5dB), peak@550(-2.0dB), peak@4000(+2.5dB), peak@320(-1.2dB) | 2.8:1@-18 | 12% |
| `TROM` | `TROM #09.wav` | `trombone` | ACTIVE | -37.14 dB | -5.26 dB | +17.1 / +0.8 dB | +0.38 | norm | on@-36.7dB | HPF 95Hz; LPF 13000Hz; peak@220(+1.5dB), peak@1400(-1.5dB), high_shelf@5500(+1.2dB) | 2.2:1@-18 | 22% |
| `TRUMP` | `TRUMP #09.wav` | `trumpet` | ACTIVE | -27.96 dB | -0.0 dB | +8.0 / +0.8 dB | -0.38 | norm | on@-45.4dB | HPF 120Hz; LPF 15000Hz; peak@320(-1.0dB), peak@2400(-2.0dB), high_shelf@9000(+1.5dB) | 2.3:1@-18 | 22% |

### Auto-Mastering & Spectral Shaping
- **Profile:** `warm_live_jazz`
- **Corrective Mastering EQ:** low_shelf@90Hz(+2.7dB), peak@210Hz(-1.6dB), peak@380Hz(-0.9dB), peak@2800Hz(+1.9dB), high_shelf@6500Hz(+3.5dB)
- **Mid/Side Processing:** Mono-locked `< 120.0 Hz` (`low S-M`: `-19.23 -> -21.53 dB`); Side boost `+0.2 dB` + air shelf (`+1.5 dB @ 5 kHz`, `>250 Hz S-M`: `-8.22 -> -7.93 dB`)
- **Final Output:** `48000 Hz / 24-bit`, RMS `-18.15 dBFS`, Peak `-1.46 dBFS` (pre-loudnorm `-10.64 LUFS` / `2.71 dBTP`)

| Octave Band | Pre-Master Rel dB | Post-Master Rel dB | Target (`warm_live_jazz`) |
| :--- | ---: | ---: | ---: |
| `sub_31_63` | -13.96 dB | -11.68 dB | -8.00 dB |
| `low_63_125` | -5.61 dB | -2.93 dB | -1.50 dB |
| `lomid_125_250` | +1.77 dB | +1.44 dB | -0.50 dB |
| `mud_250_500` | -0.20 dB | -0.72 dB | -1.50 dB |
| `mid_500_1k` | -0.02 dB | -0.27 dB | +0.00 dB |
| `upmid_1k_2k` | +0.02 dB | +0.27 dB | -0.50 dB |
| `pres_2k_4k` | -6.14 dB | -4.01 dB | -3.00 dB |
| `bril_4k_8k` | -13.67 dB | -9.70 dB | -5.50 dB |
| `air_8k_16k` | -16.94 dB | -11.65 dB | -8.50 dB |

### Auto-Detected Song Splits
| # | File (`01_Final_Master/Songs/`) | Start | End | Duration |
| :--- | :--- | ---: | ---: | ---: |
| `01` | `02_The_Jazz_Donkeys_Set_1_Track_01.wav` | `00:00` | `03:46` | 3.8 min |
| `02` | `02_The_Jazz_Donkeys_Set_1_Track_02.wav` | `04:19` | `07:24` | 3.1 min |
| `03` | `02_The_Jazz_Donkeys_Set_1_Track_03.wav` | `07:44` | `10:35` | 2.9 min |
| `04` | `02_The_Jazz_Donkeys_Set_1_Track_04.wav` | `10:56` | `15:14` | 4.3 min |
| `05` | `02_The_Jazz_Donkeys_Set_1_Track_05.wav` | `15:40` | `19:46` | 4.1 min |
| `06` | `02_The_Jazz_Donkeys_Set_1_Track_06.wav` | `19:52` | `25:44` | 5.9 min |
| `07` | `02_The_Jazz_Donkeys_Set_1_Track_07.wav` | `25:49` | `28:19` | 2.5 min |
| `08` | `02_The_Jazz_Donkeys_Set_1_Track_08.wav` | `28:25` | `36:54` | 8.5 min |
---

## Set Detail — The Jazz Donkeys — Set 2 (`pass_10` -> `03_The_Jazz_Donkeys_Set_2/`)

- **Folder:** `./03_The_Jazz_Donkeys_Set_2/`
- **Deliverables:** `01_Final_Master/03_The_Jazz_Donkeys_Set_2_Mastered_Soundtrack.wav` + `.flac` + `.mp3` · `Songs/` (8 WAVs) · `Songs_MP3/` (8 MP3s) · `02_Processed_Tracks/` (15 WAVs) · `03_Grouped_Stems/` (5 WAVs) · [mix_recipe.json](./03_The_Jazz_Donkeys_Set_2/mix_recipe.json) · [mix_report.md](./03_The_Jazz_Donkeys_Set_2/mix_report.md)

### Phase & Polarity Checks
- `OH L/OH R`: correlation `-0.0577` -> `in-phase`
- `Kick/SNR`: correlation `-0.0096` -> `in-phase`
- `PNO L/PNO R`: correlation `-0.0467` -> `in-phase`
- `KEYS L/KEYS R`: correlation `0.2009` -> `in-phase`
- `FX Submix L/FX Submix R`: correlation `0.548` -> `in-phase`

### Console Strip & Channel Mapping
| Channel | Raw Source File | Role | State | Raw ActRMS | Raw Peak | Trim / Fader | Pan | Pol | Gate | HPF/LPF & EQ | Comp | Verb Send |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `BASS` | `BASS #10.wav` | `bass` | ACTIVE | -30.27 dB | -12.72 dB | +11.3 / +1.0 dB | +0.00 | norm | off | HPF 40Hz; LPF 4800Hz; low_shelf@60(+3.2dB), peak@98(-2.0dB), peak@135(-5.5dB), peak@900(+3.5dB), peak@1800(+2.5dB); Split<180Hz + TubeHarm(22%) | 3.0:1@-19 | 0% |
| `CLARI` | `CLARI #10.wav` | `clarinet` | ACTIVE | -27.07 dB | -0.0 dB | +7.1 / +0.8 dB | -0.15 | norm | on@-38.1dB | HPF 130Hz; LPF 14500Hz; peak@300(-1.2dB), peak@1800(-2.0dB), high_shelf@8500(+1.5dB) | 2.2:1@-18 | 22% |
| `FX Submix L` | `FX Submix L #19.wav` | `fx_return_l` | MUTED (exported track) | -40.57 dB | -5.65 dB | +12.6 / -10.0 dB | -0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `FX Submix R` | `FX Submix L #20.wav` | `fx_return_r` | MUTED (exported track) | -38.9 dB | -3.93 dB | +10.9 / -10.0 dB | +0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `KEYS L` | `KEYS L #10.wav` | `keys_l` | ACTIVE | -28.6 dB | -12.3 dB | +6.6 / -0.5 dB | -0.52 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6500(+1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `KEYS R` | `KEYS R #10.wav` | `keys_r` | ACTIVE | -32.76 dB | -14.85 dB | +10.8 / -0.5 dB | +0.52 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6500(+1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `Kick` | `Kick #11.wav` | `kick` | ACTIVE | -29.8 dB | -0.83 dB | +10.8 / +1.0 dB | +0.00 | norm | on@-46.3dB | HPF 32Hz; LPF 8500Hz; low_shelf@65(+2.5dB), peak@300(-3.0dB), peak@3500(+2.0dB), peak@110(-1.8dB) | 3.2:1@-18 | 0% |
| `OH L` | `OH L #10.wav` | `overheads_l` | ACTIVE | -32.41 dB | -2.61 dB | +10.4 / -1.0 dB | -0.70 | norm | off | HPF 150Hz; peak@380(-1.5dB), peak@4200(-1.5dB), high_shelf@10000(+1.5dB), peak@320(-1.2dB) | 1.8:1@-20 | 10% |
| `OH R` | `OH R #10.wav` | `overheads_r` | ACTIVE | -42.87 dB | -11.52 dB | +20.0 / -1.0 dB | +0.70 | norm | off | HPF 150Hz; peak@380(-1.5dB), peak@4200(-1.5dB), high_shelf@10000(+1.5dB), peak@320(-1.2dB) | 1.8:1@-20 | 10% |
| `PNO L` | `PNO L #10.wav` | `piano_l` | ACTIVE | -37.13 dB | -13.91 dB | +16.1 / +0.0 dB | -0.62 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6000(+1.5dB), peak@320(-1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `PNO R` | `PNO R #10.wav` | `piano_r` | ACTIVE | -33.81 dB | -10.44 dB | +12.8 / +0.0 dB | +0.62 | norm | off | HPF 75Hz; peak@280(-2.0dB), high_shelf@6000(+1.5dB), peak@320(-1.2dB), peak@1650(-2.0dB) | 2.0:1@-18 | 16% |
| `SNR` | `SNR #10.wav` | `snare` | ACTIVE | -34.36 dB | -0.0 dB | +14.4 / +0.5 dB | +0.05 | norm | on@-52.2dB | HPF 90Hz; LPF 12000Hz; peak@200(+1.5dB), peak@550(-2.0dB), peak@4000(+2.5dB), peak@320(-1.2dB) | 2.8:1@-18 | 12% |
| `TROM` | `TROM #10.wav` | `trombone` | ACTIVE | -31.75 dB | -1.75 dB | +11.8 / +0.8 dB | +0.38 | norm | on@-45.2dB | HPF 95Hz; LPF 13000Hz; peak@220(+1.5dB), peak@1400(-1.5dB), high_shelf@5500(+1.2dB) | 2.2:1@-18 | 22% |
| `TRUMP` | `TRUMP #10.wav` | `trumpet` | ACTIVE | -29.35 dB | -0.0 dB | +9.3 / +0.8 dB | -0.38 | norm | on@-54.0dB | HPF 120Hz; LPF 15000Hz; peak@320(-1.0dB), peak@2400(-2.0dB), high_shelf@9000(+1.5dB) | 2.3:1@-18 | 22% |

### Auto-Mastering & Spectral Shaping
- **Profile:** `warm_live_jazz`
- **Corrective Mastering EQ:** low_shelf@90Hz(+0.7dB), peak@210Hz(-1.0dB), peak@380Hz(-0.8dB), peak@2800Hz(+2.3dB), high_shelf@6500Hz(+3.5dB)
- **Mid/Side Processing:** Mono-locked `< 120.0 Hz` (`low S-M`: `-22.33 -> -23.96 dB`); Side boost `+0.9 dB` + air shelf (`+1.5 dB @ 5 kHz`, `>250 Hz S-M`: `-8.87 -> -8.14 dB`)
- **Final Output:** `48000 Hz / 24-bit`, RMS `-18.15 dBFS`, Peak `-1.42 dBFS` (pre-loudnorm `-10.50 LUFS` / `3.10 dBTP`)

| Octave Band | Pre-Master Rel dB | Post-Master Rel dB | Target (`warm_live_jazz`) |
| :--- | ---: | ---: | ---: |
| `sub_31_63` | -14.04 dB | -12.88 dB | -8.00 dB |
| `low_63_125` | -2.60 dB | -0.45 dB | -1.50 dB |
| `lomid_125_250` | +0.88 dB | +0.46 dB | -0.50 dB |
| `mud_250_500` | -0.40 dB | -0.96 dB | -1.50 dB |
| `mid_500_1k` | +0.19 dB | -0.24 dB | +0.00 dB |
| `upmid_1k_2k` | -0.19 dB | +0.24 dB | -0.50 dB |
| `pres_2k_4k` | -6.77 dB | -4.60 dB | -3.00 dB |
| `bril_4k_8k` | -14.64 dB | -10.93 dB | -5.50 dB |
| `air_8k_16k` | -18.65 dB | -13.08 dB | -8.50 dB |

### Auto-Detected Song Splits
| # | File (`01_Final_Master/Songs/`) | Start | End | Duration |
| :--- | :--- | ---: | ---: | ---: |
| `01` | `03_The_Jazz_Donkeys_Set_2_Track_01.wav` | `01:23` | `06:01` | 4.6 min |
| `02` | `03_The_Jazz_Donkeys_Set_2_Track_02.wav` | `06:18` | `09:56` | 3.6 min |
| `03` | `03_The_Jazz_Donkeys_Set_2_Track_03.wav` | `10:14` | `13:30` | 3.3 min |
| `04` | `03_The_Jazz_Donkeys_Set_2_Track_04.wav` | `13:45` | `17:14` | 3.5 min |
| `05` | `03_The_Jazz_Donkeys_Set_2_Track_05.wav` | `17:30` | `20:35` | 3.1 min |
| `06` | `03_The_Jazz_Donkeys_Set_2_Track_06.wav` | `20:40` | `23:12` | 2.5 min |
| `07` | `03_The_Jazz_Donkeys_Set_2_Track_07.wav` | `23:32` | `26:42` | 3.2 min |
| `08` | `03_The_Jazz_Donkeys_Set_2_Track_08.wav` | `26:56` | `30:51` | 3.9 min |


---

## Collaborator & Re-Mixing Guide
- **Listening / Video Mastering (`01_Final_Master/`):** Use `<SetName>_Mastered_Soundtrack.wav` (48 kHz / 24-bit `-14 LUFS`) or `.flac` directly in Final Cut Pro, DaVinci Resolve, or release packaging. Individual song WAV cuts live in `01_Final_Master/Songs/`. For lightweight streaming and quick band sharing, use `<SetName>_Mastered_Soundtrack.mp3` and `01_Final_Master/Songs_MP3/*.mp3` (`192 kbps` ID3v2.3).
- **Logic Pro / DAW Re-Mixing (`02_Processed_Tracks/`):** All individual WAVs are **sample-accurate from `00:00`** (48 kHz / 24-bit mono, plus stereo `Hall_Reverb_Bus.wav`), pre-cleaned, de-boomed, and phase-checked—drag them onto parallel tracks at bar 1 beat 1.
- **Quick NLE Balance Control (`03_Grouped_Stems/`):** Stereo stems (`Drums`, `Bass`, `Keys_Piano`, `Horns`, `Hall_Reverb`) align identically to the full master for quick video-edit ducks or horn rides.
- **Non-Destructive Recipe Tweaks:** Adjust any per-channel gain, EQ, pan, or reverb send in `<Set>/mix_recipe.json` and re-run `autotube.py mix-multitrack --recipe <Set>/mix_recipe.json` without modifying `01_AUDIO_PRODUCTION/`.
- **GitStudio Sync:** When ready to share, delete `audition_previews/` if you do not want the earlier audition clips tracked, then run `./sync-large-files.sh` from the SSD project root.
