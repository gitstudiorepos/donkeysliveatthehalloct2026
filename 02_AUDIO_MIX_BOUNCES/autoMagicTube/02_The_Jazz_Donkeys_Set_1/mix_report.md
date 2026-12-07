# autoMagicTube Mix & Master Report — 02_The_Jazz_Donkeys_Set_1

- **Target Loudness:** `-14.0 LUFS` / `-1.5 dBTP`
- **Measured Master:** RMS `-18.15 dBFS` · Peak `-1.46 dBFS` · Duration `2238.971s`
- **Input Loudness (Pre-Norm):** `-10.64 LUFS` (TP `2.71 dBTP`)

## Auto-Mastering & EQ Separation Summary (`warm_live_jazz`)
- **Corrective Mastering EQ:** low_shelf@90Hz(+2.7dB), peak@210Hz(-1.6dB), peak@380Hz(-0.9dB), peak@2800Hz(+1.9dB), high_shelf@6500Hz(+3.5dB)
- **Mid/Side Shaping:** Mono-locked `< 120.0 Hz` (`low S-M`: `-19.23 -> -21.53 dB`), Side boost `+0.2 dB` + air shelf (`>250 Hz S-M`: `-8.22 -> -7.93 dB`)

| Octave Band | Pre-Master Rel dB | Post-Master Rel dB | Warm Live Jazz Target |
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

## Phase & Polarity Checks
- `OH L/OH R`: corr=`-0.0685` -> `in-phase`
- `Kick/SNR`: corr=`-0.0678` -> `in-phase`
- `PNO L/PNO R`: corr=`0.3866` -> `in-phase`
- `KEYS L/KEYS R`: corr=`0.2808` -> `in-phase`
- `FX Submix L/FX Submix R`: corr=`0.9999` -> `in-phase`

## Channel Console Strip & Acoustic Diagnostics
| Channel | Raw Source File | Identified Role | State | Active RMS | Peak | Trim / Fader | Pan | Pol | Gate | HPF/LPF & EQ | Comp | Verb Send |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `BASS` | `BASS #09.wav` | `bass` | ACTIVE | -30.62 dB | -13.09 dB | +11.6 / +1.0 dB | +0.00 | norm | off | HPF 40Hz; LPF 4800Hz; low_shelf@60(+3.2dB), peak@98(-2.0dB), peak@135(-5.5dB), peak@900(+3.5dB), peak@1800(+2.5dB); Split<180Hz + TubeHarm | 3.0:1@-19 | 0% |
| `CLARI` | `CLARI #09.wav` | `clarinet` | ACTIVE | -26.33 dB | -0.0 dB | +6.3 / +0.8 dB | -0.15 | norm | on@-36.5dB | HPF 130Hz; LPF 14500Hz; peak@300(-1.2dB), peak@1800(-2.0dB), high_shelf@8500(+1.5dB) | 2.2:1@-18 | 22% |
| `FX Submix L` | `FX Submix L #17.wav` | `fx_return_l` | MUTED | -43.7 dB | -5.75 dB | +15.7 / -10.0 dB | -0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `FX Submix R` | `FX Submix L #18.wav` | `fx_return_r` | MUTED | -42.18 dB | -3.16 dB | +14.2 / -10.0 dB | +0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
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

## Detected / Exported Songs
- `01` **Track_01**: `00:00` -> `03:46` (`0.0s`–`226.0s`, 3.8 min)
- `02` **Track_02**: `04:19` -> `07:24` (`259.0s`–`444.0s`, 3.1 min)
- `03` **Track_03**: `07:44` -> `10:35` (`464.0s`–`635.0s`, 2.9 min)
- `04` **Track_04**: `10:56` -> `15:14` (`656.0s`–`914.0s`, 4.3 min)
- `05` **Track_05**: `15:40` -> `19:46` (`940.0s`–`1186.0s`, 4.1 min)
- `06` **Track_06**: `19:52` -> `25:44` (`1192.0s`–`1544.0s`, 5.9 min)
- `07` **Track_07**: `25:49` -> `28:19` (`1549.0s`–`1699.0s`, 2.5 min)
- `08` **Track_08**: `28:25` -> `36:54` (`1705.0s`–`2214.0s`, 8.5 min)
