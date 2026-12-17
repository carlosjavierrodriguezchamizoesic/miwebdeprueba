"""Regenera blog/index.html, sitemap.xml y feed.xml a partir de data/posts.json (sin dependencias)."""
import json, html, pathlib, datetime

BASE = "https://carlosjavierrodriguezchamizoesic.github.io/miwebdeprueba/"
root = pathlib.Path(__file__).resolve().parent.parent
posts = sorted(json.loads((root / "data/posts.json").read_text(encoding="utf-8")),
               key=lambda p: p["fecha"], reverse=True)
e = html.escape

items = "\n".join(
    f'      <li><a href="posts/{e(p["slug"])}.html">{e(p["title"])}</a>'
    f'<br><small>{e(p["fecha"])}</small><p>{e(p.get("resumen", p["description"]))}</p></li>'
    for p in posts) or "      <li>Pronto publicaremos el primer artículo.</li>"

(root / "blog/index.html").write_text(f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Blog de cerrajería y seguridad del hogar en Madrid</title>
  <meta name="description" content="Consejos prácticos sobre cerraduras, seguridad del hogar y urgencias de cerrajería en Madrid.">
  <link rel="canonical" href="{BASE}blog/">
  <link rel="alternate" type="application/rss+xml" href="../feed.xml">
  <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;900&family=Caveat:wght@700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="blog.css">
</head>
<body>
  <header class="header"><div class="container nav">
    <a href="../index.html" class="logo">🔑 Cerrajería<span>Madrid</span></a>
    <nav class="menu"><a href="../index.html#contacto" class="btn btn-small">Contacto</a></nav>
  </div></header>
  <main class="container post">
    <h1>Blog de cerrajería en Madrid</h1>
    <ul class="blog-list">
{items}
    </ul>
  </main>
</body>
</html>
""", encoding="utf-8")

urls = [BASE, BASE + "blog/"] + [f'{BASE}blog/posts/{p["slug"]}.html' for p in posts]
(root / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{e(u)}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")

def rfc822(d):
    return datetime.datetime.strptime(d, "%Y-%m-%d").strftime("%a, %d %b %Y 08:00:00 +0100")

(root / "feed.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>\n'
    f"<title>Blog Cerrajería Madrid</title><link>{BASE}blog/</link><description>Consejos de cerrajería</description>\n"
    + "".join(f'<item><title>{e(p["title"])}</title><link>{BASE}blog/posts/{e(p["slug"])}.html</link>'
              f'<pubDate>{rfc822(p["fecha"])}</pubDate><description>{e(p["description"])}</description></item>\n'
              for p in posts[:20])
    + "</channel></rss>\n", encoding="utf-8")
print(f"OK: {len(posts)} posts")
