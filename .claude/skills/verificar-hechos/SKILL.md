---
name: verificar-hechos
description: Verificar de forma independiente que el borrador no inventa datos y cumple calidad; devuelve texto corregido e informe con veredicto.
---
# Verificar hechos y calidad

1. Lista **cada afirmación comprobable** del borrador (cifras, normas, plazos, procedimientos legales, nombres).
2. Para cada una: abre la URL citada y confirma que dice exactamente eso. Estado: ✅ correcta · ✏️ corregida · ❌ eliminada (sin fuente o fuente no la respalda).
3. Revisa enlaces: todos responden y no son de competidores directos (otras cerrajerías).
4. Contenido legal/seguridad (denuncias, okupación, seguros): debe remitir a fuente oficial y no dar consejo jurídico tajante.
5. Calidad: ortografía, tono de marca, sin relleno, sin repeticiones, FAQ presente, CTA presente.

## Veredicto
- **APROBAR**: 0 ❌ críticos.
- **CORREGIR**: has corregido tú los fallos menores → sigue el flujo.
- **BLOQUEAR**: la tesis del artículo depende de datos falsos o sin fuente, o hay riesgo legal. Indica qué debe rehacer el redactor.

## Salida
- `work/<fecha>/3-verificado.md`: texto con correcciones aplicadas.
- `work/<fecha>/3-informe.md`: primera línea `VEREDICTO: APROBAR|CORREGIR|BLOQUEAR`, después la tabla afirmación | estado | fuente | nota.
