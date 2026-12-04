# 2º nivel — materiales propuestos (fase 1, para aprobar)

Fecha 2026-12-04. Regla: todo sale de `docs/MATERIALES.md`. Colores calibrados contra la foto del descanso (escalera, ascensor y sala de reuniones), corrigiendo la exposición de la cámara con el blanco del muro (×1,3).

## Usa materiales que ya existen (aprobados en trastienda/bodega)
| Elemento del 2º nivel | id de la biblioteca |
|---|---|
| Muros y tabiques, parte blanca; costados de la escalera | MURO_PINTURA_BLANCA |
| Perfil gris sobre la franja azul | ZOCALO_METALICO |
| Cielo de losa a la vista | HORMIGON_LOSA |
| Pilares (continuación de los de la trastienda) | HORMIGON_PILAR (mismo material que abajo; por identificar) |
| Bandeja perforada / bandeja de rejilla | BANDEJA_PERFORADA / BANDEJA_REJILLA |
| Varillas, colgadores, soportes | GALVANIZADO_LISO |
| Tubos LED | LED_TUBO (un solo valor para todo el proyecto) |
| Marcos de ventanas y puertas, puertas con celosía (se arman con geometría, no con textura) | ALUMINIO_NATURAL |
| Vidrio del casino, oficinas y ventanas | VIDRIO_INTERIOR |
| Frigorífico del casino | PANEL_FRIGORIFICO |
| Baranda de la escalera | ACERO_PINTADO_BLANCO |
| Puerta del ascensor | INOX (satinado) |

## Pasan de la trastienda a la biblioteca (ya existen, faltaba registrarlos)
| Nuevo id | Viene de | Uso |
|---|---|---|
| FRANJAS_SEGURIDAD | kit78_tras_franjas (textura franjas_diff) | Puerta de la sala eléctrica |
| NARIZ_PELDANO | tras_nariz_esc #e3b81f r0,5 | Nariz amarilla de los peldaños |
| GOMA_NEGRA | goma #111111 r0,9 | Huella de los peldaños |
| TABLERO_METALICO | tras_tabcam_cuerpo #c9cdcc r0,45 m0,4 | Gabinetes eléctricos del pasillo |

## Nuevos (no existen; requieren tu aprobación)
| Nuevo id | Valores propuestos | Fuente |
|---|---|---|
| MURO_FRANJA_AZUL | #154092 · rugosidad 0,6 · metal 0 | Foto (medido #103170 sin corregir) |
| PISO_N2_PORCELANATO | 60×60 · claro #d6cdc7 y gris #969192 (damero del descanso) · rugosidad 0,3 · refleja con sondas | Foto; textura fotográfica CC0 a elegir con muestras |
| PERSIANA_TELA | blanco #eceae4 · rugosidad 0,9 · leve translucidez | Video del pasillo |
| PANEL_GRAFICA_AZUL | azul liso #1d7fd0 · rugosidad 0,5, sin logos (la gráfica real tiene marca) | Foto del pozo del ascensor |

## Medidas realistas (de fotos y videos, no de los esquemas)
- Escalera: 20 contrahuellas de 0,17 m (3,4 m) · huella 0,28 m · ancho 1,05 m · descanso en la esquina. Conteo de peldaños por foto: SUPUESTO ±2.
- Ascensor de 8 personas / 630 kg (cartel): cabina ≈1,1 × 1,4 m · pozo ≈1,6 × 1,9 m · puerta de 2 hojas ≈0,8 × 2,1 m.
- Puerta del ascensor en el 1er nivel: cara norte, hacia el espacio entre el ascensor y la cámara de panadería, mirando hacia merma (Cristian). En el 2º nivel: hacia el descanso.
