---
name: investigar-seo
description: Elegir el tema del día del backlog y crear un dossier SEO (intención, keyword, estructura H2/H3, preguntas, competidores y fuentes fiables).
---
# Investigar SEO

1. **Tema**: abre `data/temas.json` y toma el primero con `"estado": "pendiente"`. Compáralo con `data/posts.json` para no repetir. Si no quedan pendientes, investiga y añade 5 temas nuevos (problemas reales de cerrajería/seguridad del hogar en Madrid) y usa el primero. Marca el elegido como `"en_curso"`.
2. **Intención de búsqueda**: busca la keyword en la web (y en Ahrefs si la herramienta está disponible: volumen, KD, términos relacionados). Clasifica: informativa, transaccional o local. Si no hay dato de volumen: "sin dato".
3. **SERP / competidores**: revisa los 5 primeros resultados. Anota qué cubren, qué les falta y su longitud aproximada. Busca el hueco (ángulo diferencial).
4. **Preguntas**: recoge 5-8 preguntas reales ("Otras preguntas de los usuarios", foros, Ahrefs). Serán la FAQ.
5. **Fuentes**: mínimo 3 fuentes fiables y actuales, priorizando oficiales (BOE, Policía Nacional, Comunidad/Ayuntamiento de Madrid, OCU, INE, normas UNE/EN). Para cada dato: cifra o hecho literal + URL + fecha de consulta. Abre la URL: no cites lo que no has leído.
6. **Arquitectura**: H1 propuesto (≤60 car.), 4-6 H2 con H3 opcionales, respuesta directa de 40-60 palabras a la pregunta principal, 2 enlaces internos (rutas relativas desde `blog/posts/`: `../../index.html#servicios`, `../../index.html#contacto` u otros posts `<slug>.html` de `data/posts.json`).

## Salida: `work/<fecha>/1-dossier.md`
Secciones: Tema · Keyword principal y secundarias · Intención · Competidores y hueco · Preguntas · Fuentes (tabla dato | URL | fecha) · Estructura propuesta · Enlaces internos.
