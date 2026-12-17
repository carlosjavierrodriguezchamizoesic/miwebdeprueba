# Orquesta de contenido diario — Cerrajería Madrid

Web estática (GitHub Pages). Cada día se publica **un artículo nuevo** en `/blog/` mediante 5 agentes en cadena.
Idioma: español de España. Negocio: cerrajería urgente 24 h en Madrid (ver `index.html`).

## Flujo (ejecutar en este orden, sin saltar pasos)

| # | Agente (`.claude/agents/`) | Skill (`.claude/skills/`) | Entrada | Salida en `work/<fecha>/` |
|---|---|---|---|---|
| 1 | `investigador-seo` | `investigar-seo` | `data/temas.json` | `1-dossier.md` |
| 2 | `redactor` | `redactar-articulo` | `1-dossier.md` | `2-borrador.md` |
| 3 | `verificador` | `verificar-hechos` | `1-dossier.md`, `2-borrador.md` | `3-verificado.md`, `3-informe.md` |
| 4 | `experto-seo-geo-aeo` | `optimizar-seo-geo-aeo` | `3-verificado.md` | `4-final.md`, `4-meta.json` |
| 5 | `publicador` | `maquetar-publicar` | `4-final.md`, `4-meta.json` | `blog/posts/<slug>.html` + índice |

`<fecha>` = fecha de hoy `AAAA-MM-DD` (zona Europe/Madrid).

## Reglas del orquestador
- Lanza cada agente con la herramienta Agent (`subagent_type` = nombre del agente) y pásale la ruta de `work/<fecha>/`.
- Pasa al siguiente solo si el archivo de salida existe. Si el verificador marca `BLOQUEAR`, devuelve el borrador al redactor **una vez**; si vuelve a bloquear, no publiques y termina explicando por qué.
- Si ya existe un post con fecha de hoy en `data/posts.json`, no hagas nada.
- No inventes datos, precios, testimonios ni estadísticas. Toda cifra lleva fuente enlazada.
- `work/` no se publica (está en `.gitignore`).
- Al terminar: `python3 scripts/build_blog.py`, commit `Blog: <título>` y push (ver "Publicación").

## Publicación
Haz push a la rama de trabajo que te indique la sesión (`claude/...`). El workflow `.github/workflows/publicar.yml`
fusiona automáticamente en la rama por defecto del repositorio las ramas `claude/**` que solo tocan `blog/`, `data/`, `sitemap.xml` y `feed.xml`, y despliega GitHub Pages.
