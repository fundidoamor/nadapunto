# NADA PUNTO COM

Sitio estático HTML/CSS/JavaScript, sin compilación. Sirve esta carpeta como raíz HTTP porque las rutas comienzan por `/`.

```powershell
python -m http.server 8765
```

## Contenido

11 entradas publicables: las cuatro originales y siete nuevas (Amor Fundido Live Act, Drink and Draw, Montaña, Desperdiciada, Es extraño, AF SGG YT y WOTWS).

- `Contenido/`: originales locales. Se conservan intactos y se excluyen de Git; algunos exceden los 100 MB.
- `assets/contenido/`: versiones web, portadas y manifiesto de correspondencia con los originales.
- `archivo/<entrada>/index.html`: cada entrada con todo su material.
- La portada, Archivo y Proyectos enlazan las nuevas entradas.

Live Act contiene una fotografía de la sesión. Drink and Draw reúne 12 imágenes y dos videos. Cada beat y visual audio reactivo tiene su propia entrada. No se inventaron fechas ni información de venta.

Los videos nuevos se convierten a MP4 H.264/AAC con inicio progresivo y audio; las imágenes se optimizan y corrigen según su orientación EXIF. Las páginas de índice usan imágenes estáticas y los reproductores interiores tienen controles, sin reproducción automática.

## Regenerar la importación

Solo hace falta para modificar esta colección; el sitio publicado no necesita Python.

```powershell
python -m pip install --target .tools pillow imageio-ffmpeg
$env:PYTHONPATH = "$PWD/.tools"
python scripts/import_content.py
```

El script reutiliza medios generados existentes y regenera las siete páginas nuevas, el índice de portada, Archivo, Proyectos y el manifiesto. Para reemplazar un medio, actualiza su original y retira únicamente su versión generada antes de ejecutar el script. Las entradas y títulos están definidos en `scripts/import_content.py`.

## Publicar

Sube el commit a `main` de `fundidoamor/nadapunto`. Si Vercel sigue conectado a esa rama, comprueba el despliegue en su panel y espera a que indique Ready. Después revisa nadapunto.com con una recarga completa.

## Validación local de esta edición

16 páginas HTML y 280 referencias locales comprobadas. Los 20 archivos originales nuevos tienen una versión integrada. Se verificó en Chrome la portada a 1440 y 390 píxeles, sin desplazamiento horizontal, y las siete entradas nuevas con imágenes decodificadas y metadatos de sus siete videos cargados. JavaScript revisado con `node --check`.

Precio, tallas, existencias y contactos de venta siguen pendientes de confirmar.
