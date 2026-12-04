# 2º nivel — materiales (fase 1) — APROBADO por Cristian 2026-12-04

Fecha 2026-12-04. Regla: todo sale de `docs/MATERIALES.md`. Colores calibrados contra la foto del descanso (escalera, ascensor y sala de reuniones), corrigiendo la exposición de la cámara con el blanco del muro (×1,3).

## Usa materiales que ya existen (aprobados en trastienda/bodega)
| Elemento del 2º nivel | id de la biblioteca |
|---|---|
| Muros y tabiques, parte blanca; costados de la escalera | MURO_PINTURA_BLANCA |
| Perfil gris sobre la franja | ZOCALO_METALICO |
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

## Nuevos (aprobados 2026-12-04)
| Nuevo id | Valores | Fuente |
|---|---|---|
| MURO_FRANJA_PRIME | #0F4C5C Deep Petrol (marca PrimesMart) · rugosidad 0,6 · metal 0. **No azul real** (decisión de Cristian) | Marca |
| PISO_N2_PORCELANATO | 60×60 · claro #d6cdc7 / damero gris #969192 en el descanso · rugosidad 0,22–0,47 · sondas de reflejo · ambientCG Tiles139 CC0 recalibrada (n2piso_c / n2piso_dam_c / n2piso_n / n2piso_r) | Foto del descanso |
| PERSIANA_TELA | blanco #eceae4 · rugosidad 0,9 | Video del pasillo |
| PANEL_GRAFICA_PRIME | turquesa #2A9D8F (marca) · rugosidad 0,5 · sin marcas reales | Marca |

## Medidas realistas (de fotos y videos, no de los esquemas)
- Escalera: 20 contrahuellas de 0,17 m (3,4 m) · huella 0,28 m · ancho 1,05 m · descanso en la esquina. Conteo de peldaños por foto: SUPUESTO ±2.
- Ascensor de 8 personas / 630 kg (cartel): cabina ≈1,1 × 1,4 m · pozo ≈1,6 × 1,9 m · puerta de 2 hojas ≈0,8 × 2,1 m.
- Puerta del ascensor en el 1er nivel: cara norte, hacia el espacio entre el ascensor y la cámara de panadería, mirando hacia merma (Cristian). En el 2º nivel: hacia el descanso.
