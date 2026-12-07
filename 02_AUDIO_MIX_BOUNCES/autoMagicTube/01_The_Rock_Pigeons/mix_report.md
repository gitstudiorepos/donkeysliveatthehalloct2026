# autoMagicTube Mix & Master Report — 01_The_Rock_Pigeons

- **Target Loudness:** `-14.0 LUFS` / `-1.5 dBTP`
- **Measured Master:** RMS `-18.23 dBFS` · Peak `-1.62 dBFS` · Duration `1264.158s`
- **Input Loudness (Pre-Norm):** `-11.02 LUFS` (TP `2.32 dBTP`)

## Auto-Mastering & EQ Separation Summary (`warm_live_jazz`)
- **Corrective Mastering EQ:** low_shelf@90Hz(+3.5dB), peak@380Hz(-2.8dB), peak@2800Hz(+3.1dB), high_shelf@6500Hz(+3.5dB)
- **Mid/Side Shaping:** Mono-locked `< 120.0 Hz` (`low S-M`: `-16.81 -> -21.68 dB`), Side boost `+0.0 dB` + air shelf (`>250 Hz S-M`: `-7.27 -> -8.14 dB`)

| Octave Band | Pre-Master Rel dB | Post-Master Rel dB | Warm Live Jazz Target |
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

## Phase & Polarity Checks
- `OH L/OH R`: corr=`-0.0859` -> `in-phase`
- `Kick/SNR`: corr=`-0.0062` -> `in-phase`
- `PNO L/PNO R`: corr=`0.1867` -> `in-phase`
- `KEYS L/KEYS R`: corr=`0.2431` -> `in-phase`
- `FX Submix L/FX Submix R`: corr=`0.9977` -> `in-phase`

## Channel Console Strip & Acoustic Diagnostics
| Channel | Raw Source File | Identified Role | State | Active RMS | Peak | Trim / Fader | Pan | Pol | Gate | HPF/LPF & EQ | Comp | Verb Send |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `BASS` | `BASS #07.wav` | `bass` | ACTIVE | -32.04 dB | -12.96 dB | +13.0 / +1.0 dB | +0.00 | norm | off | HPF 40Hz; LPF 4800Hz; low_shelf@60(+3.2dB), peak@98(-2.0dB), peak@135(-5.5dB), peak@900(+3.5dB), peak@1800(+2.5dB); Split<180Hz + TubeHarm | 3.0:1@-19 | 0% |
| `CLARI` | `CLARI #07.wav` | `clarinet` | ACTIVE | -31.69 dB | -5.46 dB | +11.7 / +0.8 dB | -0.15 | norm | on@-32.0dB | HPF 130Hz; LPF 14500Hz; peak@300(-1.2dB), peak@1800(-2.0dB), high_shelf@8500(+1.5dB), peak@320(-1.2dB) | 2.2:1@-18 | 22% |
| `FX Submix L` | `FX Submix L #13.wav` | `fx_return_l` | MUTED | -35.28 dB | -0.0 dB | +7.3 / -10.0 dB | -0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
| `FX Submix R` | `FX Submix L #14.wav` | `fx_return_r` | MUTED | -32.8 dB | -0.0 dB | +4.8 / -10.0 dB | +0.80 | norm | off | HPF 250Hz; LPF 8000Hz; peak@400(-2.5dB), peak@320(-1.2dB) | 1.5:1@-18 | 0% |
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

## Detected / Exported Songs
- `01` **Track_01**: `00:00` -> `09:55` (`0.0s`–`595.0s`, 9.9 min)
- `02` **Track_02**: `10:01` -> `21:04` (`601.0s`–`1264.0s`, 11.1 min)
