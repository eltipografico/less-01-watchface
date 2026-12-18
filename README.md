# LESS 01

**A tribute to the functionalist design philosophy of Dieter Rams.**  
An independent analog watchface for the **Xiaomi Smart Band 10 Pro**, designed by El Tipo Gráfico.

<p align="center">
  <img src="preview.png" width="210" alt="Normal analog watchface with date, heart rate, temperature, steps and battery">
  &nbsp;&nbsp;
  <img src="preview-aod.png" width="210" alt="Always-on analog watchface with two white hands and yellow center">
</p>

## Features

- Circular 12-hour dial, white typography and yellow accents on a black background.
- Three dynamic hands in normal mode; only hour and minute hands in Always-on Display (AOD).
- Heart rate, local temperature, date, step count and battery level.
- Spanish day and month abbreviations.
- Native data widgets and Lua hand rendering; editable artwork and JSON layout.
- 336 × 480 display. Designed for **Smart Band 10 Pro**, not the standard Smart Band 10.

## Install

1. Download the [compiled watchface](release/LESS-01-Band10Pro.bin).
2. On iOS, import the BIN into Band Faces and transfer it to your paired Smart Band 10 Pro. Follow the app's instructions for connecting to the band.
3. Enable Always-on Display on the band if desired.

The preceding ETG Minimal 10 build was tested by its designer on the Band 10 Pro. This renamed LESS 01 build uses the same artwork and clock logic, with a different name and ID. It passes local binary inspection and Lua callback tests; the renamed build has not been physically tested. Compatibility can depend on firmware and app versions.

## Build from source

Requirements: Node.js 24+ with npm, Python 3.11–3.13 (with venv), and a terminal. On macOS or Linux:

```sh
bash setup.sh
bash build.sh
```

The build produces `dist/LESS-01-Band10Pro.bin` and `dist/LESS-01-Band10Pro.face`.
The two preview images use illustrative sample data and are not a firmware emulator.

### Customize

| Path | Purpose |
| --- | --- |
| `assets/dial.png` | Normal mode artwork and icons |
| `assets/dial-aod.png` | Always-on artwork |
| `layout.json` | Dynamic widget positions, data sources and assets |
| `script/main.lua` | Normal analog clock logic |
| `script-aod/main.lua` | AOD clock logic; no seconds subscription |
| `manifest.json` | Name, nine-digit face ID, output filename |
| `render_preview.py` | Sample data and static preview renderer |
| `calib.json` | Separate AOD script configuration |

The coordinate origin is the top-left corner. For numbers, left/center/right alignment sets the anchor at the X coordinate. The artwork is edited directly as PNG; `generate.py` is a historical prototype generator and does **not** reproduce the final manually edited art. Do not run it over your final assets unless you intend to replace them. Use a new nine-digit ID for a separately installable build.

### Tests

Run `bash build.sh` for binary validation. If you have Lua 5.3+ or compatible texlua installed:

```sh
lua test.lua
lua test-aod.lua
```

The mocks check clock angles, centered pivots and midnight rollover; they do not simulate Xiaomi firmware.

## Credits and licensing

Original artwork and project by El Tipo Gráfico. Project-specific licensing has not yet been selected; the third-party licenses below remain in force. Do not assume a license for the original artwork or code from the licenses of the dependencies.

- [band10-toolkit](https://github.com/utsabfdahal/band10-toolkit), based on commit `549abf5046ce207327ca82fdc20b0320c27a3830`, with local changes. MIT; see [vendor license](vendor/band10-toolkit/LICENSE).
- [miband-dev](https://github.com/sohamashodiya/miband-dev), based on commit `4dfb09e5b99180f2d7dc6e870ed5da2c884db758`, calibration packer adapted for 336 × 480 and separate AOD script. MIT; see [packer license](tools/face-calib/LICENSE).
- Inter font by the Inter project authors, SIL Open Font License 1.1; see [font license](fonts/LICENSE.txt).

This project is independent, unofficial and not affiliated with or endorsed by Braun, Dieter Rams, Xiaomi or Band Faces. Brand names identify the inspiration, target hardware and installation tool only. The compiler is a community tool, not an official Xiaomi product.
