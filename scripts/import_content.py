"""Import the supplied collection, retaining originals outside the published files.

Run with Python, Pillow and imageio-ffmpeg installed (or PYTHONPATH=.tools).
Existing generated media is reused; remove a generated file to rebuild it.
"""
from pathlib import Path
from html import escape
import json
import re
import subprocess
import imageio_ffmpeg
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'Contenido'
FF = imageio_ffmpeg.get_ffmpeg_exe()
NEW = [
    ('005', 'amor-fundido-live-act', 'Amor Fundido Live Act', 'Sesión / fotografía', 'Amor fundido live act', 'Fotografía de una sesión de Amor Fundido Live Act.', 'AMOR.jpg'),
    ('006', 'drink-and-draw', 'Drink and Draw', 'Encuentro / fotos y video', 'Drink and Draw', 'El material de Drink and Draw, reunido en imágenes y video.', 'portada drink.jpeg'),
    ('007', 'montana', 'Montaña — Amor Fundido', 'Música / video oficial', 'montana amor fundido video of', 'Montaña, una canción de Amor Fundido con su video oficial.', 'MONTANA.mp4'),
    ('008', 'desperdiciada', 'Desperdiciada', 'Beat / video', 'videos beats', 'Desperdiciada — beat de Amor Fundido.', 'DESPERDICIADA.mp4'),
    ('009', 'es-extrano', 'Es extraño', 'Beat / video', 'videos beats', 'Es extraño — beat de Amor Fundido.', 'ES EXTRAÑO.mp4'),
    ('010', 'af-sgg-yt', 'AF SGG YT', 'Visual audio reactivo', 'Visuales audio reactivos', 'Visual audio reactivo de Amor Fundido.', 'af sgg yt.mp4'),
    ('011', 'wotws', 'Amor Fundido — WOTWS', 'Visual audio reactivo', 'Visuales audio reactivos', 'WOTWS — visual audio reactivo de Amor Fundido.', 'AMOR FUNDIDO -WOTWS.mp4'),
]

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='\r\n') as f:
        f.write(content)

def run(args):
    result = subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', *map(str, args)], capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors='replace'))

def image(source, target):
    if not target.exists():
        with Image.open(source) as im:
            im = ImageOps.exif_transpose(im).convert('RGB')
            im.thumbnail((1800, 1800))
            im.save(target, quality=88, optimize=True)

def url(path):
    return '/' + path.relative_to(ROOT).as_posix()

def prepare(row):
    number, slug, title, kind, folder, description, cover_name = row
    destination = ROOT / 'assets' / 'contenido' / slug
    destination.mkdir(parents=True, exist_ok=True)
    source = SOURCE / folder
    files = [source / cover_name]
    if slug == 'drink-and-draw':
        files += [p for p in sorted(source.iterdir()) if p.name != cover_name and p.is_file()]
    media = []
    for i, original in enumerate(files, 1):
        if original.suffix.lower() == '.mp4':
            target = destination / f'video-{i:02}.mp4'
            poster = destination / f'video-{i:02}.jpg'
            if not target.exists():
                print('Optimizando', original.name, flush=True)
                run(['-i', original, '-map', '0:v:0', '-map', '0:a:0?', '-vf', "scale=w='min(1280,iw)':h='min(1280,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2", '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '25', '-maxrate', '3000k', '-bufsize', '6000k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', target])
            if not poster.exists():
                # These two clips open on black; use a later frame for their covers.
                timestamp = {'desperdiciada': '30', 'es-extrano': '15'}.get(slug, '1')
                run(['-ss', timestamp, '-i', target, '-frames:v', '1', '-q:v', '3', poster])
            assert target.stat().st_size < 95_000_000, f'Video demasiado grande: {target}'
            media.append(dict(type='video', src=url(target), poster=url(poster), source=str(original.relative_to(ROOT))))
        elif original.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp'):
            target = destination / f'foto-{i:02}.jpg'
            image(original, target)
            media.append(dict(type='image', src=url(target), source=str(original.relative_to(ROOT))))
    assert media
    print('Preparada:', title, len(media), 'medios', flush=True)
    return dict(number=number, slug=slug, title=title, kind=kind, description=description, href=f'/archivo/{slug}/', cover=media[0].get('poster', media[0]['src']), media=media)

HEADER = '<a class="skip-link" href="#contenido">Saltar al contenido</a><header class="site-header"><a class="brand" href="/">NADA PUNTO COM</a><nav class="main-nav" aria-label="Navegación principal"><a href="/archivo/">Archivo</a><a href="/merch/">Objetos</a><a href="/proyectos/">Proyectos</a><a href="/info/">Info</a></nav></header>'
FOOTER = '<footer><a href="/">NADA PUNTO COM</a><span>La casa de Amor Fundido · México</span><a href="#top">Volver arriba ↑</a></footer>'

def document(title, description, body):
    return f'<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{escape(description, quote=True)}"><meta name="theme-color" content="#f3f0e8"><title>{escape(title)} — Nada Punto Com</title><link rel="stylesheet" href="/style.css"></head><body id="top">{HEADER}<main id="contenido">{body}</main>{FOOTER}<script src="/script.js" defer></script></body></html>\n'

def card(e):
    return f'<article class="archive-piece"><a class="archive-piece-link" href="{e["href"]}"><div class="archive-piece-media"><img src="{e["cover"]}" alt="{escape(e["title"], quote=True)}" loading="lazy" decoding="async"></div><div class="archive-piece-caption"><span class="piece-number">{e["number"]}</span><h3>{escape(e["title"])}</h3><span class="piece-arrow" aria-hidden="true">↗</span><span class="piece-kind">{escape(e["kind"])}</span></div></a></article>'

def main():
    entries = [prepare(row) for row in NEW]
    # A still thumbnail keeps the original process video out of index-page requests.
    poster = ROOT / 'assets' / 'contenido' / 'trazo-tras-trazo-01.jpg'
    if not poster.exists():
        run(['-ss', '1', '-i', ROOT / 'trazo-tras-trazo-01.mp4', '-frames:v', '1', '-q:v', '3', poster])
    old = [
        dict(number='001', title='Trazo Tras Trazo 01', kind='Proceso / video', href='/archivo/trazo-tras-trazo-01/', cover=url(poster)),
        dict(number='002', title='Gráfica 01', kind='Ilustración / gráfica', href='/archivo/grafica-01/', cover='/grafica-01-mujer-tigre.jpeg'),
        dict(number='003', title='Tee 01', kind='Objeto / playera', href='/merch/tee-01/', cover='/merch-tee-01.png'),
        dict(number='004', title='1992', kind='Música / EP', href='/musica/1992/', cover='/1992-cover.jpg'),
    ]
    all_entries = old + entries
    for e in entries:
        figures = []
        for i, m in enumerate(e['media'], 1):
            label = escape(f'{e["title"]} / {i:02}', quote=True)
            if m['type'] == 'image':
                element = f'<img src="{m["src"]}" alt="{label}" loading="lazy" decoding="async">'
            else:
                element = f'<video src="{m["src"]}" poster="{m["poster"]}" controls playsinline preload="none" aria-label="{label}">Tu navegador no reproduce este video. <a href="{m["src"]}">Abrir video</a></video>'
            figures.append(f'<figure>{element}<figcaption>{label}</figcaption></figure>')
        body = f'<article class="entry-page"><a class="text-link" href="/archivo/">← Volver al archivo</a><header class="entry-header"><div><span class="entry-number">{e["number"]}</span><h1>{escape(e["title"])}</h1></div><div class="entry-meta"><span>{escape(e["kind"])}</span><span>Amor Fundido</span></div></header><p class="collection-intro">{escape(e["description"])}</p><div class="collection-gallery">{"".join(figures)}</div>'
        index = all_entries.index(e)
        previous = all_entries[index-1]
        following = all_entries[index+1] if index+1 < len(all_entries) else all_entries[0]
        body += f'<nav class="entry-navigation" aria-label="Otras entradas"><a href="{previous["href"]}">← {escape(previous["title"])}</a><a href="{following["href"]}">{escape(following["title"])} →</a></nav></article>'
        write(ROOT / e['href'].strip('/') / 'index.html', document(e['title'], e['description'], body))
    contents = '<nav class="archive-contents" aria-label="Índice de entradas"><p class="eyebrow">Contenido</p>'
    contents += ''.join(f'<a href="{e["href"]}"><span class="contents-number">{e["number"]}</span><span>{escape(e["title"])}</span></a>' for e in all_entries)
    contents += '</nav>'
    # New projects lead the visual sequence; numbering stays stable across all pages.
    visual_order = entries + old
    spread = '<section id="seleccion" class="archive-spread" aria-labelledby="archive-title"><div class="section-heading"><h2 id="archive-title">Una selección del archivo</h2><span>001 — 011</span></div><div class="archive-composition catalog-composition">'+contents+''.join(card(e) for e in visual_order)+'</div><div class="archive-end"><span>Dibujo, música, objetos y lo que venga.</span><a class="text-link" href="/archivo/">Ver todo el archivo ↗</a></div></section>'
    home = ROOT / 'index.html'
    markup = home.read_text(encoding='utf-8')
    markup, count = re.subn(r'<section id="seleccion".*?</section>', lambda _: spread, markup, count=1, flags=re.S)
    assert count == 1
    write(home, markup)
    for slug, title, intro, selected in [
        ('archivo', 'Archivo', 'Todo lo publicado', all_entries),
        ('proyectos', 'Proyectos', 'Amor Fundido / proyectos propios y compartidos', [old[3], old[0], *entries]),
    ]:
        body=f'<section class="listing-page"><div class="page-title"><p class="eyebrow">{intro}</p><h1>{title.upper()}</h1></div><div class="catalog-list">'+''.join(card(e) for e in selected)+'</div></section>'
        write(ROOT / slug / 'index.html', document(title, intro, body))
    write(ROOT / 'assets' / 'contenido' / 'manifest.json', json.dumps(entries, ensure_ascii=False, indent=2)+'\n')
    print('Listo: 7 entradas nuevas, 11 entradas en portada y archivo.', flush=True)

if __name__ == '__main__':
    main()
