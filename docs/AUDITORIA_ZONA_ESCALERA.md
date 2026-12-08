# Auditoría zona escalera y ascensor (v101b, 2026-12-08)

Veredicto de Cristian: NO APROBADO. Aparecen varias escaleras y el ascensor quedó fuera de su estructura (su sombra sigue en el piso).

## Cuántas versiones de escalera hay cargadas
| # | Origen | Qué es | Estado en v101b |
|---|---|---|---|
| A | Modelo del techo (techo_*.json, Blender) | `cielos_nivel2_9` escalón metálico, `_10` acero blanco (escalera del edificio) y `_11` pozo de estuco | oculta (visible = false), sigue cargada |
| B | Generador de la trastienda v57–v59 (index.html, lee el plano `TRAS_MAP_DEF`: zonas «escaleras al segundo nivel» y «ascensor») | escalera en U v58 + pozo y puerta del ascensor v59 + panel azul | **parcial**: se quitaron 13 piezas y 5 lotes v89, pero **siguen visibles 18 narices amarillas (`tras_nariz_esc`) y 31 tubos de baranda (`tras_baranda_esc`) flotando** |
| C | v100 | 2º nivel descartado | no está (se volvió a v99) |
| D | v101 | escalera y ascensor nuevos (`n2v2_*`) | visible |

## Por qué el error se repite
1. La escalera B no es un objeto: el generador la arma en tres formatos distintos (mallas sueltas, lotes unidos a los ~50 s y lotes instanciados compartidos). La limpieza de v101 buscaba por «huella» (color + caja) solo los dos primeros; los instanciados quedaron.
2. Las piezas no tienen nombre (`?`), así que no se puede saber de dónde vienen sin medirlas.
3. Se ocultó en tiempo de ejecución, encima de todas las versiones, en vez de quitarlo en su origen (dos filas del plano que lee el generador).
4. El QA no miró desde la recepción ni desde el pie de la escalera, y las narices flotantes se confundieron con la escalera nueva.
5. El ascensor se diseñó por interpretación (SUPUESTO) y se sacó de su estructura original (x −55,9..−52,03 · z 68,19..70,73), que además está horneada en la luz del piso: por eso queda la sombra.

## Lo que retiró la v101 y qué quedó sin muro
- 4 muros del pozo original (0 a 8,6 m) + letrero ASCENSOR + puerta/cabina vieja → **hueco**: cara norte (frente a la cámara de panadería), cara oeste (pasillo de cámaras, z 68,19..70,73) y el pozo completo.
- Muro norte (z 70,73) y muro este (x −52,08) de la caja de la escalera vieja → la escalera nueva se salió del límite de la recepción (x −52,03) hacia una franja donde no había piso.
- Tramo del muro alto gris x −51,94 (z 69,08..73,4).
- Cáscara: 3 piezas viejas ocultas; 4 planos (muros este y sur) reconstruidos con aberturas.

## Deuda de versiones (respuesta a «¿construir sobre versiones anteriores es un problema?»)
Sí. Un mismo lugar puede estar definido a la vez por: modelos de Blender (techo, trastienda), el generador del plano (v57–v59), el kit v78, los lotes v89 (que unen y renombran a `lote89`) y los parches posteriores (ocultar, colapsar, escala 0). Consecuencias: duplicados, objetos ocultos que se siguen cargando, piezas sin nombre, comportamiento que depende del tiempo (lotes a los 50 s) y dificultad para saber de dónde viene algo.

## Soluciones propuestas
1. Quitar en el origen: desactivar en el generador las zonas «ascensor» y «escaleras al segundo nivel» (y lo del techo) en vez de ocultar piezas.
2. Una zona = un dueño: la zona escalera/ascensor la define solo el modelo nuevo de Blender.
3. Etiqueta de origen en todo objeto creado (`userData.origen`, nombre legible) e inspector (tecla) que muestre al tocar un objeto: nombre, origen y versión.
4. Construir con lo que Cristian ya definió (no volver a preguntarlo): escalera pegada a la oficina Gamma; ascensor separado ≥1 m de la escalera en el 1er nivel, junto a un cuarto; puerta del ascensor en la cara norte (hacia panadería/merma) y en el 2º nivel hacia el descanso; en el 2º nivel la escalera llega junto al descanso y el ascensor queda entre la escalera y la sala de reuniones. NUEVO (2026-12-08): respetar la estructura original del ascensor (x −55,9..−52,03 · z 68,19..70,73), cuya sombra está horneada en el piso.
   (Los editores HTML se trabajan solo en local, nunca en el repo.)
5. Más adelante (con aprobación): versión de consolidación que elimine bloques muertos.

Inventario completo medido: `docs/inventario_zona_escalera_v101b.json` (347 piezas en la zona, 87 visibles).
