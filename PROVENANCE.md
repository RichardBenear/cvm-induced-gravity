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
| Dissimilar knots (GC96) | `7b25942`, 2026-12-03 23:59 UTC, "pair forecast frozen before the pair runs" | `201af05`, 2026-12-04 00:31 UTC |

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
| `data/gc96/forecast.json` | `results/EX-GC96/EX-GC96_forecast.json` | `53bb67215f21c264319273e789549c1e7c5d1b359daf3064169d96b69431ede1` |
| `data/gc96/scored_results.json` | `results/EX-GC96/EX-GC96_results.json` | `337d58f94677c590ee05c07ba2d02dcc9996c7d47dc2c5584b597a5af33cd5d0` |
| `data/gc96/recompute.json` | `results/EX-GC96/EX-GC96_recompute.json` | `dda92332f0923d9c4f0f7426f8a95bc735004b9553810bac6322ce43229aafe0` |
| `docs/reviews/GC96_note.md` | `results/EX-GC96/EX-GC96_note.md` | `1aa9afdd15c0613c49298224391990219d04fe16f8506f1ca21bc968fabffb65` |
| `data/gc96/records/pair_h0.15.json` | `results/EX-GC96/records/pair_h0.15.json` | `e7e9ef4e00fbe29eeae52177d3d049795dfa395324d015301cdb09074bc37419` |
| `data/gc96/records/pair_h0.2.json` | `results/EX-GC96/records/pair_h0.2.json` | `77db7a8b27e454c53772ff237de34fdd02c12e32a1987d0b23251cb940b4c054` |
| `data/gc96/records/single_h0.12_c.json` | `results/EX-GC96/records/single_h0.12_c.json` | `cbc3bc80edffd4a4b240bde55409fb284613e91e2c9e2fc0350337fcbb114dd6` |
| `data/gc96/records/single_h0.12_d.json` | `results/EX-GC96/records/single_h0.12_d.json` | `525b412fcb992f6fd35289b9402d5823a7638f7d9c63caa65ea3d168a109a87d` |
| `data/gc96/records/single_h0.12_r.json` | `results/EX-GC96/records/single_h0.12_r.json` | `3ca0fe0070c8b32d10d8fbbefdcab04537778735367cf8f0649a25a69df7b720` |
| `data/gc96/records/single_h0.15_c.json` | `results/EX-GC96/records/single_h0.15_c.json` | `177b206e76e17b9bc5182e86af6a61497e2cc53909e5a3e39afa7259e5b0fa40` |
| `data/gc96/records/single_h0.15_d.json` | `results/EX-GC96/records/single_h0.15_d.json` | `612d0173f75f018723dd606263f38fff37ab1abbc888df0a3db51779e1bb7c25` |
| `data/gc96/records/single_h0.15_r.json` | `results/EX-GC96/records/single_h0.15_r.json` | `7c380f9462b1f712f591719a7bbfa02add396c1d6a84bfd507986957e28b46b1` |
| `data/gc96/records/single_h0.1_c.json` | `results/EX-GC96/records/single_h0.1_c.json` | `af8222099af5daa034898849b86120f6b27ae423139e7e730c66daf29eabf753` |
| `data/gc96/records/single_h0.1_d.json` | `results/EX-GC96/records/single_h0.1_d.json` | `3251351b351286ac5f172fd83be02f80d9f7ce877ac3f9cb2ca4908a984b380a` |
| `data/gc96/records/single_h0.1_r.json` | `results/EX-GC96/records/single_h0.1_r.json` | `8d13c0fc761485932b253311562b125ea8c73b67347054032ff64c0bbe5ac56f` |
| `data/gc96/records/single_h0.2_c.json` | `results/EX-GC96/records/single_h0.2_c.json` | `981059b7a51eb42031f389d493f3d121ca42dd2446d18d38b7ff3323e0729cc4` |
| `data/gc96/records/single_h0.2_d.json` | `results/EX-GC96/records/single_h0.2_d.json` | `57d42db015011712bc5c4ba3dd52ccd77ab593cc4e80cc528c439052fbf31110` |
| `data/gc96/records/single_h0.2_r.json` | `results/EX-GC96/records/single_h0.2_r.json` | `447763b545fd7672eda2cf71dc844e10134ce941f16e4dab6583d0f9a2d679eb` |

## Code

`reproduce/check_static.py` and `paper/make_figures.py` are new. They import nothing from Model-Gc. The reconstruction
in `check_static.py` follows the same method as Model-Gc's separate recomputation scripts
(`src/exgc92_recompute.py`, `src/exgc95_recompute.py`, `src/exgc96_recompute.py` at the source commit) and is checked against their archived outputs
to 1e-12.

The simulation codes that produced the records (Model-Gc `src/exgc90.py`, `exgc91.py`, `exgc92.py`, `exgc95.py`,
`exgc75.py` and their dependencies) are not yet copied here. They will be added with a "rerun" path, traced per figure.
