---
name: maquetar-publicar
description: Convertir el artículo final a HTML con la plantilla del sitio, añadir JSON-LD (Article + FAQPage) y regenerar índice del blog, sitemap y feed.
---
# Maquetar y publicar

1. Lee `work/<fecha>/4-final.md` y `4-meta.json`.
2. Copia `blog/_plantilla.html` a `blog/posts/<slug>.html` y sustituye:
   - `{{TITLE}}`, `{{DESCRIPTION}}`, `{{SLUG}}`, `{{FECHA}}` (ISO), `{{FECHA_LEGIBLE}}` (p. ej. "17 de diciembre de 2026").
   - `{{CONTENIDO}}`: el Markdown convertido a HTML semántico (`h1`, `h2`, `h3`, `p`, `ul/ol`, `table`, `blockquote`, `a`). Enlaces externos con `target="_blank" rel="noopener"`.
   - `{{FAQ_JSONLD}}`: array JSON de `{"@type":"Question","name":..,"acceptedAnswer":{"@type":"Answer","text":..}}` desde `faq`.
   - Escapa `<`, `>`, `&` y comillas en metadatos.
3. Añade al principio de `data/posts.json`: `{"slug","title","description","resumen","fecha","keyword"}`.
4. En `data/temas.json` marca el tema como `"publicado"` con su `slug`.
5. Ejecuta `python3 scripts/build_blog.py` (regenera `blog/index.html`, `sitemap.xml`, `feed.xml`).
6. Comprueba: el HTML no contiene `{{`, hay un solo `<h1>`, y `python3 -c "import json;json.load(open('data/posts.json'))"` no falla.
