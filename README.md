# NADA PUNTO COM — edición editorial

Sitio estático HTML/CSS/JavaScript. No necesita instalar dependencias ni compilar.

## Cambios
Portada editorial con las cuatro obras visibles; navegación accesible; interiores compactos; presentación de Amor Fundido; controles nativos de audio con progreso; sin acento rojo.

## Actualizar GitHub
1. Descomprime NADAPUNTOCOM-editorial.zip.
2. Abre https://github.com/fundidoamor/nadapunto en la rama principal que utiliza Vercel.
3. Desde la raíz del repositorio pulsa Add file > Upload files.
4. Arrastra el CONTENIDO de la carpeta descomprimida: index.html, style.css, script.js, README.md y las carpetas archivo, info, merch, musica y proyectos. No arrastres la carpeta contenedora ni el ZIP. Conserva la estructura de subcarpetas.
5. Revisa que aparezcan rutas como archivo/grafica-01/index.html, y no NADAPUNTOCOM-editorial/archivo/grafica-01/index.html.
6. Escribe: Actualiza diseño editorial de Nada Punto Com. Pulsa Commit changes y confirma el guardado en la rama principal, si tienes permisos y no hay reglas que requieran un pull request.
7. Si Vercel está conectado a esa rama, revisa su despliegue. Después abre la web y recarga con Ctrl+F5.

El ZIP contiene solo los 12 archivos de texto que reemplazas. Los 12 medios originales siguen en el repositorio y NO deben borrarse ni moverse.

## Comprobar después de publicar
Abre las cuatro entradas, reproduce y pausa cada pista, mueve el progreso de audio y revisa el sitio desde el celular. Confirma que no aparecen imágenes rotas ni desplazamiento horizontal.

## Pendientes editoriales
Precio, tallas, existencias y contactos de venta deben confirmarse antes de habilitar pedidos. No se inventó un WhatsApp ni un perfil de Instagram. El correo provisional y el Instagram genérico se retiraron de Info hasta validar los datos.

## Revisión realizada
Se comprobaron nueve páginas, 127 referencias internas y la integridad de los 12 medios respecto al ZIP original. JavaScript revisado con node --check. No se verificó la publicación remota ni se realizó una inspección visual en navegador de esta edición.

Para probar localmente, sirve la carpeta del sitio completo como raíz de un servidor HTTP; las rutas comienzan por /. El ZIP de actualización requiere los medios que ya contiene el repositorio.
