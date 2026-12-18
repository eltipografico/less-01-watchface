# Pairing key for Xiaomi Smart Band 10 Pro

[Español](#español)

This guide explains how to retrieve the authentication key for **your own band and Xiaomi account**. The project author successfully used Xiaomi Cloud Tokens Extractor on a Mac and then Band Faces on an iPhone. Android is not required for this method.

## Before you start

- Pair your band with Mi Fitness and sync it normally. Use the same Xiaomi account and region when retrieving the key.
- The pairing/auth key is usually a 16-byte Bluetooth secret represented as 32 hexadecimal characters (0–9, a–f). It is not your Xiaomi account password or the brief numeric pairing code shown by the device.
- Keep the key, device identifiers, Xiaomi account tokens, exports and logs private. Do not paste them into GitHub issues, commit them, or send them to anyone. Recover keys only for devices and accounts that you own or are authorized to administer.
- Do not unbind or factory-reset your band when trying to install a watchface; re-pairing may require a new key.

## Method A — Xiaomi Cloud Tokens Extractor on Mac (used successfully by the author)

1. Open the original [Xiaomi Cloud Tokens Extractor repository](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor), review its instructions and download `token_extractor.zip` from its [releases](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor/releases/latest). This is an independent community utility, not an official Xiaomi product.
2. Extract the ZIP **outside this watchface repository**, e.g. into Downloads. Open Terminal and change to the extracted folder containing `token_extractor.py`. The upstream archive convention is `token_extractor`.
3. With Python 3 and venv installed, run the following in that folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python token_extractor.py
```

4. Follow the tool's interactive sign-in with the same Xiaomi account used in Mi Fitness. Prefer QR-based sign-in when the tool offers it, and complete any Xiaomi verification yourself. Choose the server for your account; for a European account it may be `de`, but use your actual region. If the tool offers searching all regions, that can help locate the band.
5. Find the entry corresponding to your **Xiaomi Smart Band 10 Pro**. For this device the retrieved `TOKEN` is used as the watchface authentication key in the documented Band 10 Pro workflow. Ensure it is the band's own 32-character hexadecimal token, not another device's credential.
6. On your iPhone, open [Band Faces](https://apps.apple.com/app/band-faces/id6826762523), select the band and paste the key when requested. Return to the [installation guide](../README.md#install-on-iphone) to transfer the BIN. Never post the key in an issue or screenshot.

The extractor may change when Xiaomi changes its login or cloud endpoints. Use its own current [installation and troubleshooting instructions](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor#manual-run-in-python) rather than entering credentials into an unrelated website or downloading a modified app.

Reference: [Gadgetbridge's Xiaomi pairing documentation](https://gadgetbridge.org/basics/pairing/huami-xiaomi-server/) and [the documented Band 10 Pro token workflow in band-face-pack](https://github.com/hassan-xsf/band-face-pack/blob/main/INSTALL.md). These are independent projects; Gadgetbridge itself is not needed for this iPhone method.

## Method B — Local iPhone data (alternative, not tested here on the Pro)

If you prefer not to sign into a third-party cloud extractor, [xiaomi-band-ios-export](https://github.com/artyomxx/xiaomi-band-ios-export#auth-key-for-gadgetbridge--co) documents local extraction from Mi Fitness's iOS data. It was tested by its own author with the standard Smart Band 10, not specifically with this Pro watchface.

1. In Files on the iPhone, go to Browse → On My iPhone → Mi Fitness, if your Mi Fitness version exposes that folder. Compress a **copy** of the folder and AirDrop it to your Mac.
2. Follow the project's [installation and local data import instructions](https://github.com/artyomxx/xiaomi-band-ios-export#ios-get-your-mi-fitness-data) in a separate private folder. Place the extracted contents in its `data/copy/` directory.
3. Run its `band-extract-key` command as described in its documentation after setting up the tool. Look for your own band's `encryptKey` / auth key, then enter it into Band Faces.
4. Keep or securely remove that private export as appropriate. Do not put the ZIP, database, health data or extracted key into this repository.

The availability of the Files folder, internal caches and key format can vary with Mi Fitness versions and regions.

## Troubleshooting

- Authentication fails: verify the band entry and key; if you recently re-paired, retrieve the current key again.
- Transfer stalls: keep the band near the iPhone, close competing apps, and if needed temporarily disable Mi Fitness Bluetooth permission on iPhone. Restore it after installation. Do not unbind the band.
- Missing device in the extractor: check the Xiaomi account and region. See the extractor's own documentation.

---

## Español

### Antes de empezar

Vincula tu propia pulsera en Mi Fitness y sincronízala. La pairing key es una clave de autenticación Bluetooth (normalmente 32 caracteres hexadecimales), distinta de la contraseña Xiaomi y del código numérico de vinculación. No compartas la clave, registros, tokens ni bases de datos; pueden contener credenciales e información de salud.

### Método A — Xiaomi Cloud Tokens Extractor desde Mac (el que utilizó el autor)

1. Descarga `token_extractor.zip` desde las [releases del proyecto original Xiaomi Cloud Tokens Extractor](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor/releases/latest). Es una herramienta comunitaria, no oficial de Xiaomi.
2. Descomprime el ZIP en Descargas o en otra carpeta privada **fuera del repositorio LESS 01**. En Terminal, entra en la carpeta que contiene `token_extractor.py`.
3. Ejecuta estos comandos con Python 3 instalado:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python token_extractor.py
```

4. Sigue el inicio de sesión interactivo con tu propia cuenta Xiaomi, la que utilizaste en Mi Fitness. Si ofrece acceso mediante QR, es preferible. Completa tú mismo las verificaciones y selecciona la región real de tu cuenta (para Europa puede ser `de`, pero depende de la cuenta).
5. Localiza la **Xiaomi Smart Band 10 Pro** y el valor `TOKEN` correspondiente a esa pulsera. Ese es el valor de 32 caracteres hexadecimales que se usa como clave de autenticación en el procedimiento documentado para este modelo. No utilices el token de otro dispositivo.
6. Abre [Band Faces](https://apps.apple.com/es/app/band-faces/id6826762523) en iPhone, selecciona tu pulsera, introduce la clave cuando te la pida y continúa con la [instalación del BIN](../README-ES.md#instalación-desde-iphone).

Si Xiaomi cambia el acceso a su nube, revisa las [instrucciones actualizadas del extractor](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor#manual-run-in-python). No introduzcas credenciales en páginas desconocidas ni descargues versiones modificadas de Mi Fitness.

### Método B — Datos locales de Mi Fitness (alternativa no probada aquí con la Pro)

El proyecto [xiaomi-band-ios-export](https://github.com/artyomxx/xiaomi-band-ios-export) explica cómo recuperar `encryptKey` desde los datos locales de Mi Fitness sin acceder a la nube.

Si tu versión de la app lo permite, en Archivos → En mi iPhone → Mi Fitness puedes comprimir una copia de la carpeta, enviarla con AirDrop al Mac y seguir la guía de ese proyecto para importar sus datos en `data/copy/` y ejecutar `band-extract-key`. El autor del extractor lo ha probado con la Band 10 estándar. No lo hemos comprobado en nuestra Band 10 Pro.

Mantén todos estos archivos y la clave fuera del repositorio. Podrían contener datos de salud y credenciales.

### Solución de problemas

Si se queda al 0 % al enviar, acerca la pulsera al iPhone, cierra las demás apps y prueba a desactivar temporalmente el permiso Bluetooth de Mi Fitness en Ajustes. Vuelve a concederlo tras la instalación. No desvincules ni restablezcas de fábrica la pulsera: puede cambiar la clave y perderse la esfera instalada. Si la autenticación falla, revisa el token y si la pulsera se ha vuelto a vincular.

Fuentes: [documentación de Xiaomi para la vinculación](https://www.mi.com/global/support/faq/details/KA-703579/), [guía de Gadgetbridge](https://gadgetbridge.org/basics/pairing/huami-xiaomi-server/), [documentación del extractor](https://github.com/PiotrMachowski/Xiaomi-cloud-tokens-extractor) y [procedimiento Band 10 Pro con TOKEN](https://github.com/hassan-xsf/band-face-pack/blob/main/INSTALL.md).
