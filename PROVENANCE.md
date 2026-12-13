# Provenance

Every data file in this repository was copied unchanged from the research repository
[RichardBenear/Model-Gc](https://github.com/RichardBenear/Model-Gc), where the work was carried out as a sequence of
numbered exploratory studies (GC92, GC95, ...). This file records where each copy came from, so that any number in the
paper can be traced back to the original run.

- **Source commit:** `4f414d065e2999ebe07ff531ecf54c73a0285e14` (Model-Gc `main`, 2026-12-06).
- **Copied:** 2026-12-06. The SHA-256 of each copy was checked against the source file at that commit.
- **Exception:** the GC123 files (`data/gc123/`, `docs/reviews/GC123_*`) come from the later Model-Gc commit
  `b41caaf` (branch `claude/project-thread-yzw1l2`, 2026-12-06), checked the same way.

## Forecasts were frozen before the runs that tested them

The commit history of Model-Gc shows the order:

| Test | Forecast committed | Results committed |
|---|---|---|
| Planar defects (GC92) | `1446996`, 2026-12-03 14:53 UTC, "calibration record frozen before pair runs" | `2fc8fd3`, 15:00 UTC |
| Bound knots (GC95) | `249e81f`, 2026-12-03 21:21 UTC, "calibration and forecasts frozen (before any pair job)" | `7d4d88c`, 21:44 UTC |
| Dissimilar knots (GC96) | `7b25942`, 2026-12-03 23:59 UTC, "pair forecast frozen before the pair runs" | `201af05`, 2026-12-04 00:31 UTC |
| Absolute knot amplitude (GC123) | `6b10b60`, 2026-12-06 20:45 UTC, "frozen absolute-amplitude forecast, before pair runs" | `b41caaf`, 21:03 UTC |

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
| `data/gc98/scored_results.json` | `results/EX-GC98/EX-GC98_results.json` | `3ca6f86e0878d9389b98b48ad07390b66052ae748544adce48beb47bd13a99a1` |
| `data/gc98/recompute.json` | `results/EX-GC98/EX-GC98_recompute.json` | `0be56244149d08e4ffc8443b6c7ba045e10ba017fdc9f65b0ce50c69ece98e16` |
| `docs/reviews/GC98_note.md` | `results/EX-GC98/EX-GC98_note.md` | `171257e45325795fd850176e53df9336bbcdddaaacae32895a9532ed0d2fbe3e` |
| `data/gc98/records/bend_h0.125_C_b10.json` | `results/EX-GC98/records/bend_h0.125_C_b10.json` | `9cd8b85403985d2caad2b525d63ed4a3d93e9787e4b75fb39af2c7e4906570d0` |
| `data/gc98/records/bend_h0.125_C_b6.json` | `results/EX-GC98/records/bend_h0.125_C_b6.json` | `105aa4b95383dd6ceefc17bf89e5e7fdaaee0ed8d56fc3204b5e7a15f1bf8c2a` |
| `data/gc98/records/bend_h0.125_C_b8.json` | `results/EX-GC98/records/bend_h0.125_C_b8.json` | `736169e4209790f51337b2ba584733caae30c0559be1c37e911ed052f625a362` |
| `data/gc98/records/bend_h0.125_R1_b10.json` | `results/EX-GC98/records/bend_h0.125_R1_b10.json` | `de0057a54c5984a97dafb1bd7bbbae6fb15547c836fc009eb22ccdea01bd4bee` |
| `data/gc98/records/bend_h0.125_R1_b6.json` | `results/EX-GC98/records/bend_h0.125_R1_b6.json` | `b141d4e0c159c8097fa8e12189ec23a02cca08ed33825030b2b6f5372b513c2d` |
| `data/gc98/records/bend_h0.125_R1_b8.json` | `results/EX-GC98/records/bend_h0.125_R1_b8.json` | `440b474f7ce375848d1286ed5dada0e2326b79deb4aa9d12dc86eedd040f3633` |
| `data/gc98/records/bend_h0.125_R2_b10.json` | `results/EX-GC98/records/bend_h0.125_R2_b10.json` | `233de485475aa4a1ec26c8fddd3f3bfceda56f6831e63c6e4ba5f8d1ea9061eb` |
| `data/gc98/records/bend_h0.125_R2_b6.json` | `results/EX-GC98/records/bend_h0.125_R2_b6.json` | `a38ec853a4c44c893483116418917dc6374f1f17de2feff73590fafb9f6f5f68` |
| `data/gc98/records/bend_h0.125_R2_b8.json` | `results/EX-GC98/records/bend_h0.125_R2_b8.json` | `f851b873e0b84a63c7a7cfc99148d3460c1ecdb18bd48ed93eef5edf085511d3` |
| `data/gc98/records/bend_h0.25_C_b10.json` | `results/EX-GC98/records/bend_h0.25_C_b10.json` | `bebcbb9d0b19d6f0bbe5620121851c7d50362f17e12fa127b3407597525c74dd` |
| `data/gc98/records/bend_h0.25_C_b6.json` | `results/EX-GC98/records/bend_h0.25_C_b6.json` | `3b2f0da92f627413c97286341909c7fb56406dd886d85d6c9d5122e897dabd42` |
| `data/gc98/records/bend_h0.25_C_b8.json` | `results/EX-GC98/records/bend_h0.25_C_b8.json` | `7742d435756ea971d848d8c0149c8423879f7060ec4b5a9ad7efc6c25dcd4e38` |
| `data/gc98/records/bend_h0.25_R1_b10.json` | `results/EX-GC98/records/bend_h0.25_R1_b10.json` | `b8ae2d894bb26bf7b4d4e52ef10260ed70eec8639319ff75840ef270b87c0e47` |
| `data/gc98/records/bend_h0.25_R1_b6.json` | `results/EX-GC98/records/bend_h0.25_R1_b6.json` | `cd21b2a6ea7419f49a7ff1c05977c03f07626d0cc4256e750d3baef216bf6e07` |
| `data/gc98/records/bend_h0.25_R1_b8.json` | `results/EX-GC98/records/bend_h0.25_R1_b8.json` | `adaa7fcc55c0888c0f3d28122e54922d1645ec64216a887c00367b326d20c200` |
| `data/gc98/records/bend_h0.25_R2_b10.json` | `results/EX-GC98/records/bend_h0.25_R2_b10.json` | `d021c3f77b436bd508e1b2ab9140967a78b7591ec8fd2c9c2c7decbb2d845aae` |
| `data/gc98/records/bend_h0.25_R2_b6.json` | `results/EX-GC98/records/bend_h0.25_R2_b6.json` | `d0c28ad557b2a873704d6da1697fe3021d337cab75262845981c240667c34284` |
| `data/gc98/records/bend_h0.25_R2_b8.json` | `results/EX-GC98/records/bend_h0.25_R2_b8.json` | `8d9307ff0baf6a78cbffdeb727ccd89ab5b9961357e98c2fa13652b57638e3d8` |
| `data/gc98/records/speed_h0.125_C.json` | `results/EX-GC98/records/speed_h0.125_C.json` | `d9a60bf24d250e38e3989be5bc8aaeb6d039d4f2b0a908e3eeddeb204a8667a8` |
| `data/gc98/records/speed_h0.125_R1.json` | `results/EX-GC98/records/speed_h0.125_R1.json` | `b88194d62bfeef4a3994707da725523e05828982faf471899a51ae8c07f5048f` |
| `data/gc98/records/speed_h0.125_R2.json` | `results/EX-GC98/records/speed_h0.125_R2.json` | `792fcdf37b37bbd436c356e08ff94faf41725bf29d469ab473e440a65e8f6851` |
| `data/gc98/records/speed_h0.25_C.json` | `results/EX-GC98/records/speed_h0.25_C.json` | `2b32b1ba77aeac80ec2a8e59b1afc612721923bbc31c2aea275321025ec9b9b0` |
| `data/gc98/records/speed_h0.25_R1.json` | `results/EX-GC98/records/speed_h0.25_R1.json` | `69dbd1b89e4c46944871448afb32e9bcc3fb681c1ea0560a50469681983942bf` |
| `data/gc98/records/speed_h0.25_R2.json` | `results/EX-GC98/records/speed_h0.25_R2.json` | `a6fc8f770890c2941a724f12265af2135cf8207006dd3eb3191ea0bf7e18ccfa` |
| `data/tensor/gc108_results.json` | `results/EX-GC108/EX-GC108_results.json` | `ecc400e64c32d17138d3e2e546ed87d07a8c65dce245e69489e5ce8b87387083` |
| `docs/reviews/GC108_note.md` | `results/EX-GC108/EX-GC108_note.md` | `e60cf2fc04148b27dcb5e03837e366edf6f0f5deffc457dda7fbcbea047bfd9d` |
| `data/tensor/gc111_results.json` | `results/EX-GC111/EX-GC111_results.json` | `f7f7589d55fd2dcbf6e487124941ee575fae9adfb1dd96b5e2f46c9a20eaef0f` |
| `docs/reviews/GC111_note.md` | `results/EX-GC111/EX-GC111_note.md` | `7fa4f8ff2570203599366e406267ecbb52f22da6148dae4b5dea1f796c532eef` |
| `data/tensor/gc112_results.json` | `results/EX-GC112/EX-GC112_results.json` | `4095b1d08aa5b2fa7f4abfcbde7e2d471dc5a9a5ed954a30f6562129c997df42` |
| `docs/reviews/GC112_note.md` | `results/EX-GC112/EX-GC112_note.md` | `2c641d2bcb00d69e6b8f777bc71ee1176300e4876cbea15fd2b2682b0083d69c` |
| `data/tensor/gc118_results.json` | `results/EX-GC118/EX-GC118_results.json` | `e222136e2c388e709f0c60217e8606ef5df31e22452d3f97853f5f3d5e3d5ab1` |
| `docs/reviews/GC118_note.md` | `results/EX-GC118/EX-GC118_note.md` | `c9fe0b56f03c32147bea31a3cfcfdb27d0dfd4c668fdc060280a8b64423299d8` |
| `data/tensor/gc119_results.json` | `results/EX-GC119/EX-GC119_results.json` | `07ad19283fff854fb986e8dbfac16b3154e2e246290e5a14c86223a74aa8e6c2` |
| `docs/reviews/GC119_note.md` | `results/EX-GC119/EX-GC119_note.md` | `e204301d4c4026e039423927af418c472eab0f2a2a3a3d8e161d23543de1492e` |
| `data/tensor/gc120_results.json` | `results/EX-GC120/EX-GC120_results.json` | `4e794335d5f7e6ba9855eb362c1b822ee40e8823b57091926b7e1bc28beab4f3` |
| `docs/reviews/GC120_note.md` | `results/EX-GC120/EX-GC120_note.md` | `0ee146f6797807daf3ee6b3b244a6acba29d9ae984603c2a138b2561b0d97fd6` |
| `data/gc123/forecast.json` | `results/EX-GC123/EX-GC123_forecast.json` | `ac8b38ba8dc4556cee855cda3f452a9c955b471ba9a20b7fa52171954d98b303` |
| `data/gc123/scored_results.json` | `results/EX-GC123/EX-GC123_scored.json` | `544574832b0c2054b3268e798de6f5fcd87f6884cc8414f1a4e9e48eaca35729` |
| `data/gc123/recompute.json` | `results/EX-GC123/EX-GC123_recompute.json` | `a713768b578e0269099650ab648681961e4c796e6b91060e7111e8f4f89e6b0b` |
| `data/gc123/records/stage0_h0.12.json` | `results/EX-GC123/records/stage0_h0.12.json` | `d3c8860fbd39cec3e3572dd993d01bea3c3232db9498e98521fb09a441cacc4f` |
| `data/gc123/records/pair_h0.12_j42.json` | `results/EX-GC123/records/pair_h0.12_j42.json` | `2a594abddec1fd79c616e31ee2a437c545708caa91f9ad5f9cda6cab3e721564` |
| `data/gc123/records/pair_h0.12_j33.json` | `results/EX-GC123/records/pair_h0.12_j33.json` | `c733239b30fab82809afab8f7cb81a8e0f52eb429c80ce6604e93a56d8ddfc5d` |
| `docs/reviews/GC123_note.md` | `results/EX-GC123/EX-GC123_note.md` | `a957b29659c6ded3badea3a707a69409df3a5265e5fe51ec3ce02d0c7c9bcfb1` |
| `docs/reviews/GC123_plan.md` | `spec/EX-GC123_plan.md` | `28cc216aee007b3f52b295a2bfeadffb2597edbff0fb47983b46edf1d7dfcb73` |

## Code

`reproduce/check_static.py` and `paper/make_figures.py` are new. They import nothing from Model-Gc. The reconstruction
in `check_static.py` follows the same method as Model-Gc's separate recomputation scripts
(`src/exgc92_recompute.py`, `src/exgc95_recompute.py`, `src/exgc96_recompute.py` at the source commit, and `src/exgc123_recompute.py` at `b41caaf`) and is checked against their archived outputs
to 1e-12.

The simulation codes that produced the records (Model-Gc `src/exgc90.py`, `exgc91.py`, `exgc92.py`, `exgc95.py`,
`exgc75.py` and their dependencies) are not yet copied here. They will be added with a "rerun" path, traced per figure.

Tensor-sector additions (2026-12-08), copied from Model-Gc commit `2726807527474b8fbcf0b7002ff29a3334f0beca`:

| file here | Model-Gc path | SHA-256 |
|---|---|---|
| `data/tensor/gc124_results.json` | `results/EX-GC124/EX-GC124_results.json` | `f5fc14c8fb5c6a058cc38a5f00fc797f5880d7139737c96573357d7ec2879bd4` |
| `docs/reviews/GC124_note.md` | `results/EX-GC124/EX-GC124_note.md` | `18c0f94a599c11104897aad468b57400b89e26f5cabe9299955362413604a20b` |
| `data/tensor/gc125_results.json` | `results/EX-GC125/EX-GC125_results.json` | `bc868fab4f931092bd018ffca17d4ce33f7b21dddf36873fed1b1e8ed3bfbd34` |
| `docs/reviews/GC125_note.md` | `results/EX-GC125/EX-GC125_note.md` | `02e28a0a92f29bc73585b81b893b267fb8965cd7125a8ba2bfa793b9b28d489b` |
| `data/tensor/gc126_results.json` | `results/EX-GC126/EX-GC126_results.json` | `d8bf7c74cf690d0c7d953c994f7ebb1e6e8d3f14061dd1c5514a964223aba164` |
| `docs/reviews/GC126_note.md` | `results/EX-GC126/EX-GC126_note.md` | `b7a9e7d8d8675c5a4f099a9d0992e16f9521718951c078c85535bf7fc7c08c29` |


## Version 2 additions (2026-12-10): studies GC127–GC133

Copied 2026-12-10 for Section 5 of the paper (version 2). The SHA-256 of each copy was checked against the source file
at the commit shown:

- `4bbb4e7` = `4bbb4e7c6d673d367162e2a28e39ebf6a4feb4cb`, Model-Gc `main` (2026-12-09, after the GC132 merge).
  GC127–GC132.
- `b63d6c6` = `b63d6c6d1dcfa9fabcc83ed62cb1c70ebf42197a`, Model-Gc branch `claude/project-thread-fyjzn9` (PR #178,
  2026-12-10), the GC133 records and notes. That branch was not yet merged when these files were copied.

All of GC127–GC133 are PI CLOSED (GC127 2026-12-08; GC128, GC129, GC130, GC131, GC132 2026-12-09; GC133
2026-12-10). The study notes are verbatim copies at the commits above, so some still say "closure pending"; the
closure markers were added to Model-Gc later.

These are **scored and recomputed outputs**, not raw records. `reproduce/check_extension.py` checks every number
quoted in Section 5 against them; it does not reconstruct them. The raw records, drivers, scorers and separate
recomputation scripts stay in Model-Gc (`results/EX-GC127/` … `results/EX-GC133/`, `src/exgc127*.py` …
`src/exgc133*.py`), and each study's plan, with its frozen forecasts, is in Model-Gc `spec/EX-GC1NN_plan.md`.
Figure 6 also reads `data/tensor/gc124_results.json` (copied for version 1.1, above).

### Forecasts were frozen before the runs (Section 5)

In each row the first commit is an ancestor of the results commit (`git merge-base --is-ancestor`, checked
2026-12-10).

| Study | Forecasts / driver committed | Results committed |
|---|---|---|
| GC127 Stage 1 | `dcdbaf6` (plan), `7c738e9` (driver before production) | `78fc227` |
| GC127 Stage 2c | `178060e` | `780088b` |
| GC128 | `f308b4a` (plan), `1e81be2` (driver and amendments before production) | `4022fa6` |
| GC129 | `fc0272c` (engine, gates, driver, scorer, recompute before production) | `47fd457` |
| GC130 | `e2fdcb2` | `f113602` |
| GC131 | `2613b59` (plan and driver before the run) | `6045ea2` |
| GC132 | `f8adfed` (forecasts), `74c02e6` (driver before any record) | `c7afee7` |
| GC133 A | `4bd01a3` (forecasts), `b55947f` (driver) | `0ec8d81` |
| GC133 B | `d5e46d8` | `bf441c9` |
| GC133 C | `4b70ec0` | `1a1ace5` |
| GC133 D | `023e035` | `af51df8` |
| GC133 E | `9b2859c` | `b63d6c6` |

| This repository | Model-Gc path | Commit | SHA-256 |
|---|---|---|---|
| `data/metric/gc127_results.json` | `results/EX-GC127/EX-GC127_results.json` | `4bbb4e7` | `582c89503af0e2654034a0d508dd687bb4ae665651bf96da8261040a20a99e39` |
| `data/metric/gc127_stage2c_results.json` | `results/EX-GC127/stage2c/results.json` | `4bbb4e7` | `69c81c0d44550780769154df0ab97000b37bcf55b92ae6a63c7d9fa9fb4e8f39` |
| `docs/reviews/GC127_note.md` | `results/EX-GC127/EX-GC127_note.md` | `4bbb4e7` | `69e8d4eea46066d6e3819412e1f1361f244a0baab90d0a26d6496bfbd4e0a42f` |
| `docs/reviews/GC127_stage2c_note.md` | `results/EX-GC127/stage2c/EX-GC127_stage2c_note.md` | `4bbb4e7` | `93ebddd7d38d12b1c16f3998078235b97050e374d7fc4e7f46d29475b344b39f` |
| `data/metric/gc128_stage0.json` | `results/EX-GC128/EX-GC128_stage0.json` | `4bbb4e7` | `4632a78234d55b0eb2c2b100cf3f80a470ae2f43b14a8d11be1f5f22063769ee` |
| `data/metric/gc128_stage2_scores.json` | `results/EX-GC128/stage2/EX-GC128_stage2_scores.json` | `4bbb4e7` | `ad8c48b494180aecc7ae7741ffe6bcb8c26061da08ece5d0d84983235ee2c227` |
| `docs/reviews/GC128_note.md` | `results/EX-GC128/EX-GC128_note.md` | `4bbb4e7` | `22986c176633f23e8d7269527b6332a8f71979698d86c0b654022b4489d25a74` |
| `data/metric/gc129_results.json` | `results/EX-GC129/EX-GC129_results.json` | `4bbb4e7` | `fd429749d5948af49cb45fc57a84740c27e1f4c7b874557f7555e6352bd8181b` |
| `data/metric/gc129_recompute.json` | `results/EX-GC129/EX-GC129_recompute.json` | `4bbb4e7` | `11f04c5c6531f70ec9fa3310870d3ec70d6d4a652e25eb54eb14ebd7d5d2fe71` |
| `data/metric/gc129_posthoc_Lt14.json` | `results/EX-GC129/posthoc_Lt14/summary.json` | `4bbb4e7` | `90046d92a131eb77ae9df4da129d174e73f9381dc733b60aed9f3f7eec31c37f` |
| `docs/reviews/GC129_note.md` | `results/EX-GC129/EX-GC129_note.md` | `4bbb4e7` | `98da8a9c5eda214c80f7258dfe45f6ea6af04ccc99070180558ca0ac18e71928` |
| `data/metric/gc130_results.json` | `results/EX-GC130/EX-GC130_results.json` | `4bbb4e7` | `78f88c4d7472fc6034de1eaba50cfc94deca35145dc2d5e9be9989be7f6a8788` |
| `data/metric/gc130_posthoc_connection_mass.json` | `results/EX-GC130/posthoc_connection_mass.json` | `4bbb4e7` | `35028e4586a6a60be43120386c31f407a3cbea3c92e767fd6287967fe6621f09` |
| `docs/reviews/GC130_note.md` | `results/EX-GC130/EX-GC130_note.md` | `4bbb4e7` | `0e9626501d6d712eb9ec5c6ebe329552ffba83e10d21a75bdd4b4005decf7e39` |
| `data/metric/gc131_results.json` | `results/EX-GC131/EX-GC131_results.json` | `4bbb4e7` | `1858c153e895ad1a1673add87bd585323d242e72fb157e4b66153ba00e4d976e` |
| `docs/reviews/GC131_note.md` | `results/EX-GC131/EX-GC131_note.md` | `4bbb4e7` | `e231aec259ad2b8377bbb06e4b1446444e786ba9ddc2626e964a62066ad3c406` |
| `data/metric/gc132_results.json` | `results/EX-GC132/EX-GC132_results.json` | `4bbb4e7` | `f86371bd86e2687db57f6df16a55d80b30ecb10175b3f0e0ee39566455aeeb3e` |
| `data/metric/gc132_recompute.json` | `results/EX-GC132/EX-GC132_recompute.json` | `4bbb4e7` | `5d10865b193b90526ee6395e335c03ef4348c1c8596bbaa00416d335d6716041` |
| `docs/reviews/GC132_note.md` | `results/EX-GC132/EX-GC132_note.md` | `4bbb4e7` | `6608a6ced37ef09823b9ddbf2bfe0f91cf4817bcca78d6a038b1dd235c998ceb` |
| `data/metric/gc133A_results.json` | `results/EX-GC133/EX-GC133_results.json` | `b63d6c6` | `df7f63f53bb4fd8ed05bb15e3dc996985b986be38f7228a4a76aed4e9961812c` |
| `docs/reviews/GC133A_note.md` | `results/EX-GC133/EX-GC133_note.md` | `b63d6c6` | `517012d6dc00f11d226a6b12fbad3b09969b045cb7b826f3cb8894bad5d294ed` |
| `data/metric/gc133B_results.json` | `results/EX-GC133/stageB/EX-GC133B_results.json` | `b63d6c6` | `0bc7d1640443e3abdd7edbf5fa77c6f2a3a1befdca90c618afbfac776838e8a0` |
| `docs/reviews/GC133B_note.md` | `results/EX-GC133/stageB/EX-GC133B_note.md` | `b63d6c6` | `c3b2884f38d4d08bf9c862bb72f2dfded4483a66f1a0b0390cbba2c734f99b88` |
| `data/metric/gc133C_results.json` | `results/EX-GC133/stageC/EX-GC133C_results.json` | `b63d6c6` | `31a31c4b6d5fa835dc1de127b7829de53e85b8468ec3eca4dbc8d7dc902680f6` |
| `docs/reviews/GC133C_note.md` | `results/EX-GC133/stageC/EX-GC133C_note.md` | `b63d6c6` | `67375a54f51ca2c1960de6a05cb2a7199fcfa975ccdeb331f5f5b215dd06ca6e` |
| `data/metric/gc133D_results.json` | `results/EX-GC133/stageD/EX-GC133D_results.json` | `b63d6c6` | `9a3d7dd766b4505e053a80c38212dd3711af108031a7848f06ccf909be673535` |
| `docs/reviews/GC133D_note.md` | `results/EX-GC133/stageD/EX-GC133D_note.md` | `b63d6c6` | `02505724d72f3ec86ae91b356c28718a64aad0cfad92c6138b60b666f63dc034` |
| `data/metric/gc133E_results.json` | `results/EX-GC133/stageE/EX-GC133E_results.json` | `b63d6c6` | `0357812e115d6614a6bb0e52a0e53bc79b18ccda8b4a4706041950aa7c276ff4` |
| `docs/reviews/GC133E_note.md` | `results/EX-GC133/stageE/EX-GC133E_note.md` | `b63d6c6` | `f84714e546d05c52cabf7b6211c7614617080fe2a3d8918a166f8f44c672e7b7` |
| `data/metric/gc134_recompute.json` | `results/EX-GC134/EX-GC134_recompute.json` | `f147ec2` | `60ce29256fdba58e0184735ca4d8376e866deea6ee0fa5017e84419992535f3c` |
| `data/metric/gc134_results.json` | `results/EX-GC134/EX-GC134_results.json` | `f147ec2` | `ac3c8956d1abd6c00548f1944fe4283db0c9785eaa9018d0a2940aa9b98f3f0a` |
| `data/metric/gc135_recompute.json` | `results/EX-GC135/EX-GC135_recompute.json` | `f147ec2` | `1429c999da8ff7f2e732253df06bb87cacb207d72be29f0013b7794224e25305` |
| `data/metric/gc135_results.json` | `results/EX-GC135/EX-GC135_results.json` | `f147ec2` | `1cfcb741f39db628b2d03f6e8a6a341a863a7ad7589ea025b56b493cfa4872ce` |
| `data/metric/gc136_results.json` | `results/EX-GC136/EX-GC136_results.json` | `f147ec2` | `919ccaa274e39882de205ff83d15012b88d59953a44e4b141cfc927cf4d0f6da` |
| `data/metric/gc137_results.json` | `results/EX-GC137/EX-GC137_results.json` | `f147ec2` | `54a80f926e659f220d7f4d453e6f9cf07a9232539823c2cf7815b1d349d1a7b1` |
| `data/metric/gc140_recompute.json` | `results/EX-GC140/EX-GC140_recompute.json` | `f147ec2` | `bba0d96974454f2ede2eff5b95219bba6161d5765fc2764ac5a6035760a3cc98` |
| `data/metric/gc140_results.json` | `results/EX-GC140/EX-GC140_results.json` | `f147ec2` | `56e576b8c167a3ff125c69be8d334e25feb0c52aec8cc30f18c095c2246a6805` |
| `data/metric/gc141_recompute.json` | `results/EX-GC141/EX-GC141_recompute.json` | `f147ec2` | `e32cd4aae34803d0f46ccd31e26f10a7c625b231ef000d2ae5f38aa0c3fccbb1` |
| `data/metric/gc141_results.json` | `results/EX-GC141/EX-GC141_results.json` | `f147ec2` | `70ad23e22aa4c629bd8cebcd3b78ad7a5a233ba655617716ad398e2e3b0150af` |
| `data/metric/gc142_recompute.json` | `results/EX-GC142/EX-GC142_recompute.json` | `7a32a5a` | `9eca34e4197968076a6de82db8df619ad0a547e2528a11bcee1f1cab0b6defef` |
| `data/metric/gc142_results.json` | `results/EX-GC142/EX-GC142_results.json` | `7a32a5a` | `049c2f2de6cba85d16943f991d3f7c1e4179578c45a0a70c02f7617e7dbcd0e7` |
| `docs/reviews/GC134_note.md` | `results/EX-GC134/EX-GC134_note.md` | `f147ec2` | `e4c052826b6d23a83e26bcac0be414aef63555f282341a1ae0f1032eabcee4e1` |
| `docs/reviews/GC135_note.md` | `results/EX-GC135/EX-GC135_note.md` | `f147ec2` | `769b8efd90ae072bb4836da67a34de584907a5cab8e215a09191d538d8fde6c7` |
| `docs/reviews/GC136_note.md` | `results/EX-GC136/EX-GC136_note.md` | `f147ec2` | `1e0ffbc214fc8c860b5a1c6bac99ca3db98a1802379a7af05b4d3cca6e006751` |
| `docs/reviews/GC137B1_note.md` | `results/EX-GC137/EX-GC137B1_note.md` | `f147ec2` | `0cf4b3efab483c80b795a3072e89b4aa5a07d32d1827e3499b7e4a3a10d58430` |
| `docs/reviews/GC137_note.md` | `results/EX-GC137/EX-GC137_note.md` | `f147ec2` | `218a493256a17e00ada37a22ac16dd95152e44dccdc95a930e0825bd4ed4c5f5` |
| `docs/reviews/GC139_note.md` | `results/EX-GC139/EX-GC139_note.md` | `f147ec2` | `ca01ecfb09fe30ec94a1b7c7dee85559dfe58910eaa6fa459fb84fcbf9364a16` |
| `docs/reviews/GC140_note.md` | `results/EX-GC140/EX-GC140_note.md` | `f147ec2` | `0e77f08e5fd8900f219b5a9c7940f67a27fa5eb034aae8dbbf84140500cd2480` |
| `docs/reviews/GC141_note.md` | `results/EX-GC141/EX-GC141_note.md` | `f147ec2` | `ba9073d8e863a6945161568633623d31bf04777b90d1f446712f01511269f3ce` |

## Version 3.2 additions (2026-12-13): studies GC144 and GC145 (the cosmological constant)

Copied from Model-Gc `main` at `a31a961`; scored and recomputed outputs plus the study notes, checked by
`reproduce/check_extension.py`. Raw records, drivers, scorers and recomputation scripts stay in Model-Gc
(`results/EX-GC144/`, `results/EX-GC145/`, `src/exgc144*.py`, `src/exgc145*.py`).

| Study | Forecasts / driver committed | Results committed |
|---|---|---|
| GC144 | `0dc2cfe` (plan, driver, scorer, recompute) | `fee7316` |
| GC145 | `9c90945` (plan, driver, scorer, recompute) | `89296bf` |

In each row the first commit is an ancestor of the results commit (checked 2026-12-13).

| This repository | Model-Gc path | Commit | SHA-256 |
|---|---|---|---|
| `data/metric/gc144_recompute.json` | `results/EX-GC144/EX-GC144_recompute.json` | `a31a961` | `3a8748d6c253816dac2b40746f3cb04ddd750888bef8369ac21fc5284be731cb` |
| `data/metric/gc144_results.json` | `results/EX-GC144/EX-GC144_results.json` | `a31a961` | `00150dae93c9ca9e15161e8271af1d57a99ea48e58188c237912bd9acaef7a22` |
| `data/metric/gc145_recompute.json` | `results/EX-GC145/EX-GC145_recompute.json` | `a31a961` | `333994e87b3c3956be9d800bb94b83f67843b750da3c39ab9e28f5e089fa54ae` |
| `data/metric/gc145_results.json` | `results/EX-GC145/EX-GC145_results.json` | `a31a961` | `fa1fbb7b472bf5b784443f03f4d6f7ec742c2ab8e03205f17a1bca58462ab8ea` |
| `docs/reviews/GC144_note.md` | `results/EX-GC144/EX-GC144_note.md` | `a31a961` | `0d9ac20eea90949da2f582041c816a0cd23777dae069b08f6ef9925be9582797` |
| `docs/reviews/GC145_note.md` | `results/EX-GC145/EX-GC145_note.md` | `a31a961` | `14899017e68c55ffc0cee25a276c60679d22daaacf325a1e5c21f9bd5f654df4` |
