# LESS 01 — El Tipo Gráfico

**Homenaje independiente a la filosofía de diseño de Dieter Rams.**

Esfera analógica para la **Xiaomi Smart Band 10 Pro** realizada por [El Tipo Gráfico](https://eltipografico.com).

[English](README.md) · [Descargar BIN](release/LESS-01-Band10Pro.bin) · [Instalación](#instalación-desde-iphone) · [Compilación](#compilación-desde-el-código-fuente)

<p align="center">
  <img src="docs/mockups/less-01-active.png" width="46%" alt="Pantalla activa, simulación de producto">
  <img src="docs/mockups/less-01-aod.png" width="46%" alt="Pantalla siempre activa, simulación de producto">
</p>

<p align="center"><em>Pantalla activa y Always-on Display. Mockups generados con IA a partir de la esfera real; no son fotografías.</em></p>

## Características

- Reloj circular de 12 horas, tipografía blanca y detalles en amarillo.
- Agujas de horas, minutos y segundos en modo normal.
- Frecuencia cardiaca, temperatura local, fecha, pasos y batería.
- Fecha con abreviaturas en español.
- AOD con horas y minutos y punto central amarillo, sin indicadores ni segundero.
- Resolución 336 × 480, widgets nativos y agujas mediante Lua.

Diseñada para **Smart Band 10 Pro**, no la Band 10 estándar. El prototipo ETG Minimal se instaló correctamente desde iPhone con Band Faces. La compilación LESS 01 utiliza el mismo diseño y lógica, con un nombre e ID nuevos, y supera la validación local; el resultado puede variar según la versión de firmware.

## Instalación desde iPhone

No necesitas Android ni compilar el proyecto.

1. Descarga [LESS-01-Band10Pro.bin](release/LESS-01-Band10Pro.bin) y guárdalo en Archivos del iPhone (o envíalo desde el Mac con AirDrop).
2. Instala [Band Faces](https://apps.apple.com/es/app/band-faces/id6826762523), de Kai-Chin Huang, disponible para iOS 17 o posterior. Es la app que usamos, no la aplicación de nombre parecido MiBandFaces.
3. Asegúrate de haber vinculado previamente la pulsera a tu cuenta en Mi Fitness. Si Band Faces solicita la pairing key, consulta la [guía de recuperación de clave](docs/PAIRING-KEY.md#español).
4. Abre Band Faces, permite Bluetooth, selecciona tu pulsera e introduce su clave si la solicita.
5. Abre el BIN con Band Faces desde el menú Compartir de Archivos, o impórtalo desde la app.
6. Inicia el envío y espera a que termine, con los dispositivos cerca. Si quieres utilizar Always-on Display, actívalo en los ajustes de pantalla de la pulsera.

Si se queda al 0 %, cierra otras apps de esferas y prueba a desactivar temporalmente el permiso Bluetooth de Mi Fitness en Ajustes del iPhone. Después del envío, vuelve a conceder el permiso a Mi Fitness. No desvincules ni restablezcas la pulsera para recuperar la conexión: podrías invalidar la clave. Cuando cambie la vinculación, comprueba si necesitas obtener una nueva.

### Previsualizaciones del código

<p align="center">
  <img src="preview.png" width="210" alt="Vista previa del modo normal">
  <img src="preview-aod.png" width="210" alt="Vista previa del modo AOD">
</p>

Los valores mostrados son ejemplos y el brillo/refresco en AOD dependen del firmware.

## Compilación desde el código fuente

Requisitos: Node.js 24 o superior con npm y Python 3.11–3.13 con venv.

```sh
git clone https://github.com/eltipografico/less-01-watchface.git
cd less-01-watchface
bash setup.sh
bash build.sh
```

Si ya tienes el repositorio en tu Mac (por ejemplo `~/Git/less-01-watchface`), ejecuta solo los dos últimos comandos desde su carpeta raíz.

Se generan `dist/LESS-01-Band10Pro.bin`, `dist/LESS-01-Band10Pro.face` y ambas vistas previas. La compilación no necesita claves ni cuentas de Xiaomi.

### Editar en Nova

- `assets/dial.png`: diseño e iconos del modo normal.
- `assets/dial-aod.png`: fondo de la pantalla siempre activa.
- `layout.json`: posiciones y vínculos de los datos.
- `script/main.lua`: lógica de las tres agujas.
- `script-aod/main.lua`: lógica AOD sin segundos.
- `manifest.json`: nombre, ID de nueve cifras y nombre de salida.
- `render_preview.py`: previsualizaciones con valores de ejemplo.

No ejecutes `generate.py` sobre el proyecto final: es un generador de una versión anterior y sustituiría los PNG personalizados. Cambia el ID si deseas instalar una variante independiente. Ejecuta `bash build.sh` después de editar.

Con Lua 5.3+ instalado, también puedes ejecutar las pruebas `lua test.lua` y `lua test-aod.lua`.

## Licencias y créditos

- Código fuente propio: [MIT](LICENSE).
- Diseño gráfico original: [CC BY-NC 4.0](LICENSE-ARTWORK.md). Puedes compartirlo y adaptarlo para fines no comerciales, con atribución a El Tipo Gráfico. Para usos comerciales del diseño, contacta con el autor.
- Las herramientas comunitarias y la tipografía Inter conservan sus licencias originales. Consulta los [créditos completos](README.md#credits-and-licensing).

Proyecto no oficial e independiente, sin afiliación ni aprobación de Braun, Dieter Rams, Xiaomi o Band Faces.
