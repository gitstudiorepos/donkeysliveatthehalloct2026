# autoMagicTube Mix & Master Report — 03_The_Jazz_Donkeys_Set_2

- **Target Loudness:** `-14.0 LUFS` / `-1.5 dBTP`
- **Measured Master:** RMS `-18.15 dBFS` · Peak `-1.42 dBFS` · Duration `1933.898s`
- **Input Loudness (Pre-Norm):** `-10.50 LUFS` (TP `3.10 dBTP`)

## Auto-Mastering & EQ Separation Summary (`warm_live_jazz`)
- **Corrective Mastering EQ:** low_shelf@90Hz(+0.7dB), peak@210Hz(-1.0dB), peak@380Hz(-0.8dB), peak@2800Hz(+2.3dB), high_shelf@6500Hz(+3.5dB)
- **Mid/Side Shaping:** Mono-locked `< 120.0 Hz` (`low S-M`: `-22.33 -> -23.96 dB`), Side boost `+0.9 dB` + air shelf (`>250 Hz S-M`: `-8.87 -> -8.14 dB`)

| Octave Band | Pre-Master Rel dB | Post-Master Rel dB | Warm Live Jazz Target |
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

## Phase & Polarity Checks
- `OH L/OH R`: corr=`-0.0577` -> `in-phase`
- `Kick/SNR`: corr=`-0.0096` -> `in-phase`
- `PNO L/PNO R`: corr=`-0.0467` -> `in-phase`
- `KEYS L/KEYS R`: corr=`0.2009` -> `in-phase`
- `FX Submix L/FX Submix R`: corr=`0.548` -> `in-phase`

## Channel Console Strip & Acoustic Diagnostics
| Channel | Raw Source File | Identified Role | State | Active RMS | Peak | Trim / Fader | Pan | Pol | Gate | HPF/LPF & EQ | Comp | Verb Send |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `BASS` | `BASS #10.wav` | `bass` | ACTIVE | -30.27 dB | -12.72 dB | +11.3 / +1.0 dB | +0.00 | norm | off | HPF 40Hz; LPF 4800Hz; low_shelf@60(+3.2dB), peak@98(-2.0dB), peak@135(-5.5dB), peak@900(+3.5dB), peak@1800(+2.5dB); Split<180Hz + TubeHarm | 3.0:1@-19 | 0% |
| `CLARI` | `CLARI #10.wav` | `clarinet` | ACTIVE | -27.07 dB | -0.0 dB | +7.1 / +0.8 dB | -0.15 | norm | on@-38.1dB | HPF 130Hz; LPF 14500Hz; peak@300(-1.2dB), peak@1800(-2.0dB), high_shelf@8500(+1.5dB) | 2.2:1@-18 | 22% |
| `FX Submix L` | `FX Submix L #19.wav` | `fx_return_l` | MUTED | -40.57 dB | -5.65 dB | +12.6 / -10.0 dB | -0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `FX Submix R` | `FX Submix L #20.wav` | `fx_return_r` | MUTED | -38.9 dB | -3.93 dB | +10.9 / -10.0 dB | +0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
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

## Detected / Exported Songs
- `01` **Track_01**: `01:23` -> `06:01` (`83.0s`–`361.0s`, 4.6 min)
- `02` **Track_02**: `06:18` -> `09:56` (`378.0s`–`596.0s`, 3.6 min)
- `03` **Track_03**: `10:14` -> `13:30` (`614.0s`–`810.0s`, 3.3 min)
- `04` **Track_04**: `13:45` -> `17:14` (`825.0s`–`1034.0s`, 3.5 min)
- `05` **Track_05**: `17:30` -> `20:35` (`1050.0s`–`1235.0s`, 3.1 min)
- `06` **Track_06**: `20:40` -> `23:12` (`1240.0s`–`1392.0s`, 2.5 min)
- `07` **Track_07**: `23:32` -> `26:42` (`1412.0s`–`1602.0s`, 3.2 min)
- `08` **Track_08**: `26:56` -> `30:51` (`1616.0s`–`1851.0s`, 3.9 min)
