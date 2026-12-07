# autoMagicTube Combined Audition Pack Report (Steps 1, 2 & 3)

- **Source Folder (Read-Only):** `/Volumes/PeteSSD/donkeys/donkeysliveatthehalloct2026/01_AUDIO_PRODUCTION/02_Logic_Pro_Sessions/LiveAtTheHallOct172026/Audio Files`
- **Audition Folder:** `/Volumes/PeteSSD/donkeys/donkeysliveatthehalloct2026/02_AUDIO_MIX_BOUNCES/autoMagicTube/audition_previews`
- **Solo Reference Pass:** `pass_10` (`22:06`–`22:51`)

## Step 1 — Multi-Moment 20s Pass Snapshots (`snapshots/`)
| Pass | Early (5–33%) | Mid (33–67%) | Late (67–95%) |
| :--- | :--- | :--- | :--- |
| `pass_07` (21.1m) | `04:32` (-38.41 dB) | `11:06` (-31.95 dB) | `16:56` (-30.01 dB) |
| `pass_09` (37.3m) | `02:05` (-28.11 dB) | `14:42` (-28.63 dB) | `31:53` (-30.96 dB) |
| `pass_10` (32.2m) | `09:22` (-25.92 dB) | `13:00` (-24.89 dB) | `22:18` (-25.51 dB) |

## Step 2 — 45s Golden Full-Band Slices
| Pass | Window | Active Instruments | autoMagicTube Mix | Dry Sum A/B |
| :--- | :--- | :--- | :--- | :--- |
| `pass_09` | `14:15` (+45s) | BASS, Kick, SNR, OH L, PNO R, PNO L, TRUMP, TROM, CLARI | `golden_pass_09_45s_autoMagicTube_mix.mp3` | `golden_pass_09_45s_dry_raw_sum.mp3` |
| `pass_10` | `22:06` (+45s) | BASS, Kick, SNR, OH L, PNO R, PNO L, TRUMP, TROM, CLARI | `golden_pass_10_45s_autoMagicTube_mix.mp3` | `golden_pass_10_45s_dry_raw_sum.mp3` |

## Step 3 — Per-Track Console Settings (`pass_10`, Loudness-Matched @ `-18 LUFS`)
| Channel | Role | Mix State | Raw ActRMS | Trim | Pol | Gate | HPF & EQ | Verb Send |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- | ---: |
| `BASS` | `bass` | ACTIVE | -30.27 dB | +11.3 dB | norm | off | HPF 35Hz; peak@85(+2.0), peak@250(-2.5), peak@1100(+1.5) | 0% |
| `CLARI` | `clarinet` | ACTIVE | -27.07 dB | +7.1 dB | norm | on@-38.1dB | HPF 130Hz; peak@300(-1.2), peak@1800(-2.0), high_shelf@8500(+1.5) | 22% |
| `FX Submix L` | `fx_return_l` | MUTED | -40.57 dB | +12.6 dB | norm | off | HPF 250Hz; peak@400(-2.5), peak@320(-1.2) | 0% |
| `FX Submix R` | `fx_return_r` | MUTED | -38.9 dB | +10.9 dB | norm | off | HPF 250Hz; peak@400(-2.5), peak@320(-1.2) | 0% |
| `KEYS L` | `keys_l` | ACTIVE | -28.6 dB | +6.6 dB | norm | off | HPF 75Hz; peak@280(-2.0), high_shelf@6500(+1.2) | 16% |
| `KEYS R` | `keys_r` | ACTIVE | -32.76 dB | +10.8 dB | norm | off | HPF 75Hz; peak@280(-2.0), high_shelf@6500(+1.2) | 16% |
| `Kick` | `kick` | ACTIVE | -29.8 dB | +10.8 dB | norm | on@-46.3dB | HPF 32Hz; low_shelf@65(+2.5), peak@300(-3.0), peak@3500(+2.0) | 0% |
| `OH L` | `overheads_l` | ACTIVE | -32.41 dB | +10.4 dB | norm | off | HPF 150Hz; peak@380(-1.5), peak@4200(-1.5), high_shelf@10000(+1.5), peak@320(-1.2) | 10% |
| `OH R` | `overheads_r` | ACTIVE | -42.87 dB | +20.0 dB | norm | off | HPF 150Hz; peak@380(-1.5), peak@4200(-1.5), high_shelf@10000(+1.5), peak@320(-1.2) | 10% |
| `PNO L` | `piano_l` | ACTIVE | -37.13 dB | +16.1 dB | norm | off | HPF 75Hz; peak@280(-2.0), high_shelf@6000(+1.5), peak@320(-1.2) | 16% |
| `PNO R` | `piano_r` | ACTIVE | -33.81 dB | +12.8 dB | norm | off | HPF 75Hz; peak@280(-2.0), high_shelf@6000(+1.5), peak@320(-1.2) | 16% |
| `SNR` | `snare` | ACTIVE | -34.36 dB | +14.4 dB | norm | on@-52.2dB | HPF 90Hz; peak@200(+1.5), peak@550(-2.0), peak@4000(+2.5), peak@320(-1.2) | 12% |
| `TROM` | `trombone` | ACTIVE | -31.75 dB | +11.8 dB | norm | on@-45.2dB | HPF 95Hz; peak@220(+1.5), peak@1400(-1.5), high_shelf@5500(+1.2) | 22% |
| `TRUMP` | `trumpet` | ACTIVE | -29.35 dB | +9.3 dB | norm | on@-54.0dB | HPF 120Hz; peak@320(-1.0), peak@2400(-2.0), high_shelf@9000(+1.5) | 22% |
