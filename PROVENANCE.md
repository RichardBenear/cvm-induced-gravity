# Provenance

Every data file in this repository was copied unchanged from the research repository
[RichardBenear/Model-Gc](https://github.com/RichardBenear/Model-Gc), where the work was carried out as a sequence of
numbered exploratory studies (GC92, GC95, ...). This file records where each copy came from, so that any number in the
paper can be traced back to the original run.

- **Source commit:** `4f414d065e2999ebe07ff531ecf54c73a0285e14` (Model-Gc `main`, 2026-12-06).
- **Copied:** 2026-12-06. The SHA-256 of each copy was checked against the source file at that commit.

## Forecasts were frozen before the runs that tested them

The commit history of Model-Gc shows the order:

| Test | Forecast committed | Results committed |
|---|---|---|
| Planar defects (GC92) | `1446996`, 2026-12-03 14:53 UTC, "calibration record frozen before pair runs" | `2fc8fd3`, 15:00 UTC |
| Bound knots (GC95) | `249e81f`, 2026-12-03 21:21 UTC, "calibration and forecasts frozen (before any pair job)" | `7d4d88c`, 21:44 UTC |

In each case the forecast commit is an ancestor of the results commit (`git merge-base --is-ancestor`).

## File map

| This repository | Model-Gc path at the source commit | SHA-256 |
|---|---|---|
| `data/gc92/calibration.json` | `results/EX-GC92/EX-GC92_calibration.json` | `62547a44aea1a2d18fdf1f60a3b7d9ebcf6dccb84d6eb008e6327330698ffc48` |
| `data/gc92/results.json` | `results/EX-GC92/EX-GC92_results.json` | `2bdeb4d81be55e579112449bed2aca97e9fe75486a2450a04140e0c203d16db3` |
| `data/gc92/recompute.json` | `results/EX-GC92/EX-GC92_recompute.json` | `6d1e944cf531cbcaf33855b44e2d5e15338cd77417d090d16d71e42a59db54d7` |
| `data/gc95/calibration.json` | `results/EX-GC95/EX-GC95_calibration.json` | `7830eed6b1a4cdae8448874c1bb391ece2d32dfbff5c623a432648877e08f1db` |
| `data/gc95/gradcheck.json` | `results/EX-GC95/EX-GC95_gradcheck.json` | `904bbe49eb2dc5dd0d0ed4567eee0b0866478f6fbc3585452368eac6271f2403` |
| `data/gc95/scored_results.json` | `results/EX-GC95/EX-GC95_results.json` | `42ee508603ab37cc43244da5826b6a3d98e7dac3fa811a86ff55821420e02826` |
| `docs/reviews/GC92_note.md` | `results/EX-GC92/EX-GC92_note.md` | `852bab2ac27cc426a3c377d7e7cef6e5b3194cc893d5939fe49fa9d1b5e7988c` |
| `docs/reviews/GC95_note.md` | `results/EX-GC95/EX-GC95_note.md` | `e32f4dac361670150043beb8c6818b9684adaa15066ecc84232621bbb96f2e2f` |
| `docs/reviews/GC92_codex_review.md` | `review/EX-GC92_codex_review.md` | `b5b055434be79806fac5bc51dff942f47377d77da5cf9b963920106e053b8007` |
| `docs/reviews/GC95_codex_review.md` | `review/EX-GC95_codex_review.md` | `0113cc318e9e138ef0861b37dcce42bc5109176ee5ba1d06e0311e8512af5246` |
| `data/gc95/records/ax15.json` | `results/EX-GC95/records/ax15.json` | `b4d7700d06de737062e074f47606e639fa446b56b71e454a8fccbb45de1a06d1` |
| `data/gc95/records/ax15_half.json` | `results/EX-GC95/records/ax15_half.json` | `7998ff9049e452944273f5dc0b5c35eabf57278afc888e6ff4feb2d8b63f7722` |
| `data/gc95/records/ax20.json` | `results/EX-GC95/records/ax20.json` | `9eb46e4a7fe11b6b7583362c45dd4dc0574057b2f39453dde0dec87743dafea6` |
| `data/gc95/records/ax25.json` | `results/EX-GC95/records/ax25.json` | `b781e45ca805dde0c3c5022ed249d9e5002ba3c9bbd191cc70d9912986f99895` |
| `data/gc95/records/ax25_half.json` | `results/EX-GC95/records/ax25_half.json` | `50baac5ce1e3fe26b3a091055b98efd9106c02b3a662446aa704e311d0256bf7` |
| `data/gc95/records/ax30.json` | `results/EX-GC95/records/ax30.json` | `610c8cee9287e2894af0d89212d1ca4c60cf79093b6afa74ca2ad9beab2c6fe8` |
| `data/gc95/records/ax33_h015.json` | `results/EX-GC95/records/ax33_h015.json` | `fb9c0eab59a3c7bc8a9e46db71f25dec2a0d7b1869cef0340fdea552302490d8` |
| `data/gc95/records/ax40.json` | `results/EX-GC95/records/ax40.json` | `32ad65ca1fa40b4f8aa3c6fa37e1d50240056b356c086a54e1fafa9968d92e06` |
| `data/gc95/records/ax40_half.json` | `results/EX-GC95/records/ax40_half.json` | `f96d047ab353b2facc0aabc30dc7a2bfeb4336cf4d8975ce692f32b10789153c` |
| `data/gc95/records/ax50.json` | `results/EX-GC95/records/ax50.json` | `7ec4e9828d7f48fd00673a5c6b373176e070da032b0ddd38c153aa98d5461ee8` |
| `data/gc95/records/b_ax15.json` | `results/EX-GC95/records/b_ax15.json` | `006954165bb393eaf4c6ae8863c845b5dea1161c4954a67b181069dcd48449ce` |
| `data/gc95/records/b_ax15_half.json` | `results/EX-GC95/records/b_ax15_half.json` | `2615bb80896ff17f501aa6ec9ff92c0191b37c53e2d3ca4792844d8f4d1ebfe9` |
| `data/gc95/records/b_ax25.json` | `results/EX-GC95/records/b_ax25.json` | `dbb64295bf94782a6fb7f8665bf6cb8262add57d6033e45c2d58fed3356982b3` |
| `data/gc95/records/b_ax25_half.json` | `results/EX-GC95/records/b_ax25_half.json` | `36ed331d89643f3d799e6622f53b36d9e9246b065a8bef286ace16d2834dd58c` |
| `data/gc95/records/b_fa15.json` | `results/EX-GC95/records/b_fa15.json` | `6d4299d06b9671a6baf4b01a6207ff12a4cce2a387e18ae61f40aa2d4e186c1a` |
| `data/gc95/records/fa15.json` | `results/EX-GC95/records/fa15.json` | `b3a05b3967d14219b2a57932b909fc83137c1b7e16e538beb1d8c7bb2514bb96` |
| `data/gc95/records/fa20.json` | `results/EX-GC95/records/fa20.json` | `eb99cbef985c9f03cddf4bc014840b65d6ac0a57d9f38d18c5dc84ac0fff715b` |
| `data/gc95/records/fa28.json` | `results/EX-GC95/records/fa28.json` | `1e55e5e5c764d5403feabbc5469d41a65333721d70557c9a5d75acb05d440863` |
| `data/gc95/records/floor.json` | `results/EX-GC95/records/floor.json` | `1ae8343554d14c4735deaee551f5e2658c3d48f3343333ac36a46bfbb464fd9c` |

## Code

`reproduce/check_static.py` and `paper/make_figures.py` are new. They import nothing from Model-Gc. The reconstruction
in `check_static.py` follows the same method as Model-Gc's separate recomputation scripts
(`src/exgc92_recompute.py`, `src/exgc95_recompute.py` at the source commit) and is checked against their archived outputs
to 1e-12.

The simulation codes that produced the records (Model-Gc `src/exgc90.py`, `exgc91.py`, `exgc92.py`, `exgc95.py`,
`exgc75.py` and their dependencies) are not yet copied here. They will be added with a "rerun" path, traced per figure.
