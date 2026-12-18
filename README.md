# LESS 01

**A tribute to the functionalist design philosophy of Dieter Rams.**

An independent analog watchface for the **Xiaomi Smart Band 10 Pro**, designed by [El Tipo Gráfico](https://eltipografico.com).

[Español](README-ES.md) · [Download the BIN](release/LESS-01-Band10Pro.bin) · [Installation](#install-on-iphone) · [Build from source](#build-from-source)

<p align="center">
  <img src="docs/mockups/less-01-active.png" width="46%" alt="LESS 01 active mode, product mockup">
  <img src="docs/mockups/less-01-aod.png" width="46%" alt="LESS 01 always-on mode, product mockup">
</p>

<p align="center"><em>Active display (left) and Always-on Display (right). AI-generated product mockups based on the actual watchface; illustrative, not photographs.</em></p>

## Features

- Circular 12-hour analog dial with white typography and yellow accents on a black background.
- Live hour, minute and second hands in active mode.
- Heart rate, local temperature, date, steps and battery level.
- Spanish day and month abbreviations.
- Dedicated Always-on Display (AOD) with only the hour and minute hands and yellow center dot.
- 336 × 480 display, editable artwork and JSON layout, native data widgets and Lua hand rendering.

**Compatibility:** Xiaomi Smart Band 10 Pro only (not the standard Smart Band 10). The ETG Minimal predecessor was installed successfully via Band Faces on the designer's iPhone. The renamed LESS 01 build uses the same artwork and clock logic with a different name and ID; it has passed local binary and Lua checks. Device behavior can vary with firmware and app versions.

## Install on iPhone

You do not need an Android phone or the build tools to install the ready-made BIN.

### 1. Download the watchface and app

- [LESS-01-Band10Pro.bin](release/LESS-01-Band10Pro.bin) — ready to install.
- [Band Faces on the App Store](https://apps.apple.com/app/band-faces/id6826762523) by Kai-Chin Huang (iOS 17 or later).
- [Mi Fitness on the App Store](https://apps.apple.com/app/mi-fitness-xiaomi-wear-lite/id1493500777) for the initial pairing of your band.

Band Faces is the app used successfully for this project; it is **not** the similarly named MiBandFaces watchface editor. The developer's App Store listing identifies the standard Band 10 as tested; author testing is the basis for using it with this Pro watchface.

### 2. Obtain the pairing key

Pair and synchronize your own band in Mi Fitness as usual before attempting installation. Band Faces may need the band's Bluetooth authentication secret, also called the pairing key or auth key. It is normally 32 hexadecimal characters, not the Xiaomi account password or the short pairing-confirmation code.

Follow the [pairing key guide](docs/PAIRING-KEY.md). The author used Xiaomi Cloud Tokens Extractor on a Mac; the guide also explains a local-data alternative. Keep the key and any Mi Fitness exports private.

Do not unbind the band from your Xiaomi account or factory-reset it simply to transfer a face: doing so may invalidate the key.

### 3. Transfer over Bluetooth

1. Save the BIN to Files on your iPhone, for example by downloading it in Safari or using AirDrop from your Mac.
2. Open Band Faces and allow Bluetooth access. Select your band and enter its pairing key if requested.
3. Import the BIN through the iOS share sheet (open/share with Band Faces), or select it from Files in the app.
4. Start the transfer. Keep the iPhone close to the band and wait for completion.
5. The app should activate the new face. Enable Always-on Display in the band's display settings if desired.

If the upload remains at 0% or is interrupted, close other watchface apps and try temporarily disabling Mi Fitness's Bluetooth permission in iPhone Settings, then retry with Band Faces. Do not remove the association in Mi Fitness. Restore Mi Fitness's Bluetooth permission once installation is complete so that normal syncing can resume. If authentication fails, verify the key and whether it has changed since your last pairing. If necessary, restart the band and retry; do not install files meant for other models.

### Actual software previews

<p align="center">
  <img src="preview.png" width="210" alt="Normal mode: rendered watchface at sample values">
  <img src="preview-aod.png" width="210" alt="AOD: rendered watchface at sample time">
</p>

These are previews generated from the actual source assets, not measurements from a live device. AOD brightness and refresh behavior are controlled by the band's firmware.

## Build from source

Requirements: Node.js 24+ with npm, Python 3.11–3.13 (with venv), and a terminal.

On macOS or Linux:

```sh
git clone https://github.com/eltipografico/less-01-watchface.git
cd less-01-watchface
bash setup.sh
bash build.sh
```

If you already cloned the repository, run the last two commands from its root. The setup script installs Python and Node dependencies locally, and the build produces `dist/LESS-01-Band10Pro.bin` and `dist/LESS-01-Band10Pro.face`. It regenerates the normal and AOD software previews. No account or Bluetooth secrets are needed to compile.

### Customize

| Path | Purpose |
| --- | --- |
| `assets/dial.png` | Normal mode artwork and icons |
| `assets/dial-aod.png` | Always-on artwork |
| `layout.json` | Dynamic widget positions, data sources and assets |
| `script/main.lua` | Normal analog clock logic |
| `script-aod/main.lua` | AOD logic, without seconds updates |
| `manifest.json` | Name, nine-digit face ID, output filename |
| `render_preview.py` | Sample data and static preview renderer |
| `calib.json` | Separate AOD script configuration |

The coordinate origin is the top-left corner. For numbers, left/center/right alignment sets the anchor at the X coordinate. The artwork is edited directly as PNG; the historical `generate.py` prototype does **not** reproduce the final manually edited art. Do not run it over your final assets unless you intend to replace them. Use a new nine-digit ID for a separately installable build.

### Tests

Run `bash build.sh` for binary validation. If you have Lua 5.3+ or compatible texlua installed:

```sh
lua test.lua
lua test-aod.lua
```

The mocks check clock angles, centered pivots and midnight rollover; they do not simulate Xiaomi firmware.

## Credits and licensing

Original watchface artwork and project by El Tipo Gráfico.

- **Source code:** [MIT License](LICENSE).
- **Original artwork:** [CC BY-NC 4.0](LICENSE-ARTWORK.md). The compiled BIN includes this artwork; sharing and adapting the original design is permitted for noncommercial purposes with attribution. Contact El Tipo Gráfico for commercial artwork licensing.
- [band10-toolkit](https://github.com/utsabfdahal/band10-toolkit), based on commit `549abf5046ce207327ca82fdc20b0320c27a3830`, with local changes. MIT; see [vendor license](vendor/band10-toolkit/LICENSE).
- [miband-dev](https://github.com/sohamashodiya/miband-dev), based on commit `4dfb09e5b99180f2d7dc6e870ed5da2c884db758`, calibration packer adapted for 336 × 480 and separate AOD script. MIT; see [packer license](tools/face-calib/LICENSE).
- Inter font by the Inter project authors, SIL Open Font License 1.1; see [font license](fonts/LICENSE.txt).

This project is independent, unofficial and not affiliated with or endorsed by Braun, Dieter Rams, Xiaomi or Band Faces. Brand names identify the inspiration, target hardware and installation tool only. The compiler is a community tool, not an official Xiaomi product.
