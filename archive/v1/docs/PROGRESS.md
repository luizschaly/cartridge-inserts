# Progress log

## 2026-12-16: v1, all five calibers

Built in order, each reviewed (render and watertight check) before the next.

| Id | Cartridge | Rim Ø / OAL (mm) | Grid | Hole Ø × depth (mm) | Tray W × L × H (mm) | Status |
|---|---|---|---|---|---|---|
| `9mm-luger` | 9mm Luger | 9.96 / 29.69 | 10×5 = 50 | 10.46 × 13.36 | 134.2 × 80.9 × 15.0 | ✅ reviewed |
| `45-acp` | .45 ACP | 12.19 / 32.39 | 10×5 = 50 | 12.69 × 14.58 | 156.5 × 92.1 × 16.2 | ✅ reviewed |
| `38-special` | .38 Special | 11.18 / 39.37 | 10×5 = 50 | 11.68 × 17.72 | 146.4 × 87.0 × 19.3 | ✅ reviewed (see note) |
| `22-lr` | .22 LR | 7.06 / 25.40 | 10×10 = 100 | 7.56 × 11.43 | 105.2 × 116.2 × 13.0 | ✅ reviewed |
| `308-win` | .308 Win | 12.01 / 71.12 | 5×4 = 20 | 12.51 × 30.00 (capped) | 80.2 × 76.2 × 31.6 | ✅ reviewed |

Dimensions are SAAMI maximums. All meshes are watertight.

### Differences between variants
- **Capacity follows common retail box counts**: 50 for pistol, 100 for .22 LR, 20 for .308.
- **.308 Win** is the only tray that hits the 30 mm depth cap; without the cap it would need 32 mm.
- **.22 LR** has the smallest pitch (9.96 mm). Its 2.4 mm walls are the thinnest relative to hole size, so print one first to check the fit.
- **Rimmed rounds** (.38 Special, .22 LR) are sized on the rim, so they fit base-down or nose-down.

### Open items
- **".38 TPC"** wasn't a cartridge we recognized, so v1 assumes **.38 Special**. If you meant .380 ACP (rim 9.50, OAL 25.0) or something else, change the entry in `calibers.json` and rebuild.
- Test-print a small coupon to tune `hole_clearance` for your printer.
