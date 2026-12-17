---
name: optimizar-seo-geo-aeo
description: Optimizar un texto verificado para SEO clásico, GEO (citabilidad en motores generativos) y AEO (respuestas directas/fragmentos destacados) sin cambiar hechos.
---
# Optimizar SEO / GEO / AEO

## SEO
- Keyword principal en H1, primer párrafo, un H2 y el slug. Secundarias repartidas de forma natural (nada de relleno).
- `title` ≤ 60 caracteres, `description` 140-155 caracteres con beneficio + "Madrid".
- Slug corto en minúsculas con guiones, sin tildes ni stopwords.
- 2-3 enlaces internos con anclas descriptivas.

## GEO (motores generativos)
- Cada H2 empieza con una frase autocontenida que responda por sí sola (citable fuera de contexto).
- Entidades explícitas: "Madrid", "Policía Nacional", nombres de normas (p. ej. UNE-EN 1303) en vez de pronombres.
- Datos con fuente junto a la frase, no al final.
- Añade un bloque `> **En resumen:**` con 3-4 viñetas tras la introducción.

## AEO (respuestas directas)
- Respuesta de 40-60 palabras justo bajo el H1.
- H2/H3 formulados como preguntas reales cuando encaje.
- Pasos en lista numerada; comparativas en tabla.
- La FAQ se marcará como `FAQPage` en JSON-LD.

**No añadas ni cambies datos, cifras o fuentes.**

## Salida
- `work/<fecha>/4-final.md`
- `work/<fecha>/4-meta.json`:
```json
{"title":"","description":"","slug":"","keyword":"","fecha":"AAAA-MM-DD","resumen":"1 frase para el listado","faq":[{"q":"","a":""}]}
```
