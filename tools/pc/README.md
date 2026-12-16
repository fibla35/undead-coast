# Herramientas de Undead Coast PC

- `mixamo/`: pasar FBX de Mixamo a `www/a/anims.json`.
  1. `npm i three` dentro de esta carpeta.
  2. `python3 -m http.server 8795`.
  3. Editar `FILES` en `ext3.py` (clave: ruta del .fbx) y ejecutarlo; genera un json.
  4. Fusionarlo con `www/a/anims.json` (dict.update).
- `tests/`: pruebas con Playwright y Chrome (servidor en `www`: `python3 -m http.server 8765`).
  - `err.py`: errores al cargar.
  - `clips.py` + `sheet.py`: hoja de fotogramas de un clip (`window.__CLIPZ`).
- `models/`: `shrink.py IN OUT caras [tex]` reduce un GLB sin romper la textura; `jpgtex.py` pasa la textura a JPG. El modelo se guarda como `www/a/glb_<clave>.js` (`export default "base64"`).
- `mkweb.py`: monta la copia web para la página de prueba (la página está casi en el límite de 256 MB: tras montarla, borrar `a/glb_m_gondola2.js` y reducir `anims.json` a la mitad de fotogramas).
