# Reglas del proyecto (fuente: decisiones del dueño, Cristian)

Actualizado: 2026-12-15. Si una regla de otro documento contradice esta lista, manda la fecha más reciente.

## Versiones y trabajo
- v103 es la última versión aprobada. No se toca: las mejoras se hacen en una copia (hoy `/v120/`).
- Respaldo antes de editar; cada versión publicada se anota en la bitácora con su número.
- Demostrar antes de asumir: probar en el navegador, en el mismo camino de carga que usa el dueño
  (visor de claude.ai = JSON; GitHub Pages = binario). Decir siempre qué entorno se probó.
- Las decisiones ya tomadas están en la bitácora y en LECCIONES: no volver a preguntarlas.

## Contenido
- El modelo se hace en Blender. Sin logos ni marcas reales; la marca ficticia PrimesMart/PRIME sí
  (paleta teal #0F4C5C, #187C81, #2A9D8F, #A8DADC, #E0F7F4, #F7FFFD; sin azul ni amarillo saturados).
- Personas solo como IDs. Excepción de textura: solo las personas pueden tener texturas reducidas.
- Fuera del repo público: editores y planos HTML, fotos del local, guía de marca, reglamento del proyecto web.
- Texturas: ambientCG/Poly Haven (CC0) preferidas; la carpeta local «texturas» está autorizada; ProyectG no.
- Lo no verificado = SUPUESTO.

## Texturas (regla v2, 2026-12-10)
- Nunca bajar la resolución (al bajarla «se veía de cartón»).
- KTX2 UASTC permitido solo en la copia entregada, la fuente queda intacta; cada textura pasa
  PSNR ≥ 42 dB y SSIM ≥ 0,98 contra la fuente, con captura lado a lado; aprobación por zona.
- Normales que no pasan la prueba quedan en WebP (decisión v113, opción A).

## Materiales
- Fuente única: `docs/MATERIALES.md` y `docs/materiales.json`. Ningún bloque inventa materiales.
- Si se pide «pon hormigón aquí» y hay varias entradas, mostrar las opciones.
- Cambiar un material aprobado solo con captura antes/después. Referencia de calidad: trastienda y bodega.

## Geometría y limpieza
- Quitar en el origen (generador o dato del plano), no ocultar encima. Si hay que ocultar: por nombre,
  con lista escrita de lo retirado y lo repuesto. Una zona = un solo dueño.
- Pedir inventario de origen y preguntar antes de retirar piezas. Lo estructural no se mueve sin confirmación.
- El tramo bajo del 2º nivel en el pasillo oeste (losa a 3,2 m, x −59,2..−56, z 18,2..69,0) no se modifica.
- Cielo real: steel deck pintado blanco en todo el local; el cielo modular de vinos se queda.

## Rendimiento
- Base 30 FPS (más es mejor) en su PC: i5-7200U, Intel HD 620, Chrome. Medir con Blender cerrado,
  pestaña del simulador al frente, A/B en la misma sesión (el ruido entre corridas es ±5 ms).
- Lo caro medido: oclusión en tiempo real (+27–29 ms) y brillo (+10–14 ms). Luz horneada ≈ +2,5 ms.

## QA
- Capturas ≥ 1400 px de cada zona tocada y veredicto explícito (APROBADO / CON NOTAS / NO APROBADO,
  bloqueantes, mayores, menores, no verificado visualmente).
- Los números prueban datos, no apariencia.
