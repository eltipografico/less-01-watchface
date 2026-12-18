# LESS 01 — El Tipo Gráfico

Esfera analógica para Xiaomi Smart Band 10 Pro. Homenaje independiente a la filosofía de diseño de Dieter Rams. Consulta el [README principal](README.md) para características, créditos y licencias.

## Edición en Mac (Nova)

1. Instala Node.js 24 o superior y Python 3.11–3.13.
2. En la raíz del proyecto, ejecuta `bash setup.sh` una vez para instalar las dependencias.
3. Edita `assets/dial.png` o `assets/dial-aod.png`, y ajusta las posiciones en `layout.json`. En `script/main.lua` está la pantalla normal; `script-aod/main.lua` es la AOD sin segundero.
4. Si necesitas instalar una variante distinta, cambia el ID de nueve cifras en `manifest.json`.
5. Ejecuta `bash build.sh`. Verás las dos previsualizaciones `preview.png` y `preview-aod.png` y el BIN en `dist/`.
6. Importa el BIN en Band Faces. La versión compilada de esta entrega también se encuentra en `release/`.

No ejecutes `generate.py` sobre el proyecto final: es un generador de una versión anterior y sustituiría los PNG personalizados. Las imágenes finales comprobadas están en las carpetas de assets y scripts.

La compilación y los tests locales no reemplazan la prueba en la pulsera. La variante LESS 01 mantiene la gráfica y los scripts de ETG Minimal 10, con nuevo nombre e ID.
