# Biblioteca de materiales — Backroom Bodega

Versión 2 · 2026-12-04 · fuente: inventario automático de v99 y v100 en el simulador. Datos máquina: `docs/materiales.json`.

## Regla
- Ningún bloque nuevo inventa materiales. Usa un **id** de esta lista (mismos valores, misma textura).
- Si un material no existe: se propone, Cristian lo aprueba y recién ahí se agrega aquí.
- Cuando Cristian dice «pon hormigón aquí»: se usa la entrada de la lista; si hay más de una, se le muestran las opciones.
- Referencia de calidad: **trastienda y bodega** (aprobadas). Lo nuevo se ajusta a ellas, no al revés.
- Cambiar un material aprobado solo con captura antes/después y aprobación.

## Qué controla cada valor
- **Color / textura**: cómo se ve. **Rugosidad**: 0 = espejo, 1 = mate; decide cuánto refleja.
- **Metalicidad**: 0 = pintura, plástico, hormigón; 1 = metal desnudo.
- **Relleno emisivo**: luz falsa para que la escena nocturna no quede negra; debe ser parejo entre zonas.
- **Sombras**: dependen de la forma y la luz, no del material (salvo vidrio y mallas).
- **Reflejos del piso (sondas v96)**: dependen de la rugosidad del piso y del color de lo que lo rodea.

## Pisos

### `PISO_BALDOSA_GRANITICA` — Baldosa granítica gris (medida de la palmeta: SUPUESTO, sin medir) (trastienda, recepción, vestíbulo, bodega)
- **Referencia**: trastienda · tras_piso / tras_piso_baldosa · **Estado**: APROBADO (v94–v97)
- **Valores**: Standard · color #959595 · rugosidad 1.0 · metalicidad 0.0 · relleno emisivo = textura × 0,22 · env 0.3
- **Textura**: piso_c_t39.webp (+ piso_n_t39 normal 0,22, piso_r_t39 rugosidad) · ambientCG Tiles039 CC0, desaturada · **Escala**: repetición 1/3,6 (3,6 m por textura)
- **Refleja**: sí: sondas por zona (v96, aprobado) · **Sombra**: recibe
- **Variantes que hoy difieren**: bodega · nave_piso_baldosa: misma textura y valores, SIN relleno emisivo
- **Recomendación**: Diferencia intencional o no: verificar con captura lado a lado antes de unificar (la bodega tiene sus propias luces horneadas).

### `PISO_PATIO_HORMIGON` — Radier de hormigón del patio con juntas
- **Referencia**: trastienda_ext · patio_piso + patio_piso_juntas · **Estado**: EXISTENTE (patio con correcciones pendientes)
- **Valores**: Standard · color #e2e2de · rugosidad 1.0 · metalicidad 0.0 · relleno emisivo #141414
- **Textura**: textura propia (embebida) + juntas dibujadas · **Escala**: —
- **Refleja**: no · **Sombra**: recibe
- **Recomendación**: Mantener.

### `PISO_SALA_TERRAZO` — Piso de sala de ventas (terrazo claro)
- **Referencia**: sala · sala_piso · **Estado**: EXISTENTE
- **Valores**: Standard · color #f4f4f1 · rugosidad 0.32 · metalicidad 0.02 · relleno emisivo #383836
- **Textura**: dibujada en el navegador (canvas) + normal · **Escala**: repetición 0,833
- **Refleja**: sí (rugosidad baja) · **Sombra**: recibe
- **Variantes que hoy difieren**: sala_piso_textil (alfombra)
- **Recomendación**: Mantener; a futuro reemplazar el canvas por textura fotográfica (regla de texturas reales).

### `PISO_N2_PORCELANATO` — Porcelanato 60×60 gris claro del 2º nivel (foto del pasillo)
- **Referencia**: 2º nivel · n2_piso_ceramica (v100) · **Estado**: APROBADO (2026-12-04)
- **Valores**: Standard · color #ffffff · rugosidad 0.3 · metalicidad 0.0 · relleno emisivo = textura × 0,22 (igual que la trastienda) · env 0.35
- **Textura**: n2piso_c.webp (claro) / n2piso_dam_c.webp (damero del descanso) + n2piso_n normal 0,25 + n2piso_r rugosidad 0,22–0,47 · ambientCG Tiles139 CC0, desaturada 75 %, contraste local 55 %, calibrada a #d6cdc7 (claro) y #969192 (gris) · **Escala**: 6 × 6 baldosas de 0,6 m por textura (3,6 m)
- **Refleja**: sí: sondas de reflejo (como el piso de la trastienda) · **Sombra**: recibe
- **Variantes que hoy difieren**: damero gris/claro en el descanso frente a escalera y ascensor
- **Recomendación**: Comparar con la foto del descanso en el QA de v101.

## Muros y cielos

### `MURO_PINTURA_BLANCA` — Muro interior pintado blanco
- **Referencia**: bodega · nave_pintura_blanca / tras_pintura_blanca · **Estado**: REFERENCIA PROPUESTA
- **Valores**: Standard · color #e4e2dc · rugosidad 0.9 · metalicidad 0.0 · relleno emisivo #373735 × 0,45 · env 1.0
- **Textura**: sin textura de color + normal propia · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Variantes que hoy difieren**: trastienda · sala_muro_trastienda / sala_muro_bajo_n2 / sala_muro_bodega: Lambert + canvas (sin rugosidad ni reflejo); trastienda · tras_blanco #eeefec r0,5 (objetos del kit, casilleros); edificio · pintura_interior (textura 2048) r0,85; edificio · muro_bruto (textura 2048) r0,9; vestíbulo · tras_parante_blanco #e8e7e2 r0,6; 2º nivel · n2_muro_blanco #efefec r0,85 (v100)
- **Recomendación**: 6 blancos distintos para el mismo muro. Unificar al menos el 2º nivel ya mismo; los muros de la trastienda (Lambert) solo con capturas y tu aprobación, porque cambian algo aprobado. Pendiente real: muro de la sala visto desde la trastienda es blanco con parches de yeso.

### `MURO_FRANJA_PRIME` — Franja inferior de muros (1,2 m) del 2º nivel — en la tienda real es azul; en la simulación va en el color de la marca PrimesMart
- **Referencia**: marca PrimesMart · Deep Petrol (muros estructurales) · **Estado**: APROBADO (2026-12-04, Cristian: color de su marca, no azul real)
- **Valores**: Standard · color #0F4C5C · rugosidad 0.6 · metalicidad 0.0 · relleno emisivo = color × 0,22 · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Recomendación**: Nunca azul saturado: la marca lo prohíbe.

## Hormigón

### `HORMIGON_LOSA` — Losa / cielo de hormigón a la vista
- **Referencia**: trastienda · hormigon_losa (cielos_nivel2_3) · **Estado**: APROBADO (v94)
- **Valores**: Standard · color #ffffff · rugosidad 0.9 · metalicidad 0.0 · relleno emisivo #7c7c7c
- **Textura**: cielo_c34_c.webp + cielo_c34_n.webp · ambientCG Concrete034 CC0 · **Escala**: según UV del edificio
- **Refleja**: no · **Sombra**: recibe
- **Variantes que hoy difieren**: 2º nivel · n2_hormigon #c4c4c0 SIN textura (estructura de la escalera, v100); edificio · panel_hormigon (textura 2048, muros prefabricados)
- **Recomendación**: La escalera del 2º nivel debe usar HORMIGON_LOSA (misma textura).

### `HORMIGON_PILAR` — Pilares de hormigón de la trastienda (suben al 2º nivel)
- **Referencia**: trastienda · mallas fusionadas (lote89) · **Estado**: NO IDENTIFICADO
- **Valores**: ? · color ? · rugosidad None · metalicidad None · relleno ?
- **Textura**: ? · **Escala**: —
- **Refleja**: no · **Sombra**: proyecta y recibe
- **Recomendación**: Las mallas fusionadas pierden el nombre del material: identificar en la próxima sesión con captura y fijar aquí.

## Paneles

### `PANEL_FRIGORIFICO` — Panel sándwich blanco de cámaras de frío
- **Referencia**: trastienda · kit78_tras_panel / kit78_tras_techo_cam · **Estado**: APROBADO
- **Valores**: Standard · color #ffffff · rugosidad 0.42 · metalicidad 0.05 · relleno emisivo = textura × 0,3 · env 0.35
- **Textura**: panel_limpio.webp (sin manchas ovaladas, v94) + normal · **Escala**: según UV del kit
- **Refleja**: leve · **Sombra**: recibe
- **Variantes que hoy difieren**: 2º nivel · n2_panel_frigo #f3f3f2 sin textura (frigorífico del casino, v100)
- **Recomendación**: Frigorífico del casino debe usar PANEL_FRIGORIFICO.

## Metales

### `GALVANIZADO_LISO` — Acero galvanizado (piezas chicas: soportes, remates, perfiles)
- **Referencia**: trastienda · kit78_tras_galv · **Estado**: APROBADO
- **Valores**: Standard · color #ced0ce · rugosidad 0.38 · metalicidad 1.0 · relleno emisivo #676867 · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: sí (metal) · **Sombra**: proyecta
- **Variantes que hoy difieren**: kit78_tras_varilla #c4c7c8 r0,4 m0,9; kit78_tras_remate #dadddd; kit78_tras_bolardo #d4d7d7; edificio · acero_galv (textura galvanizado_diff, m0,15); edificio · escalon_metal; 2º nivel · n2_varilla, n2_bandeja_perf (v100)
- **Recomendación**: Varillas y colgadores del 2º nivel → GALVANIZADO_LISO. Las 4 variantes del kit son tan cercanas que se pueden fundir sin cambio visible.

### `BANDEJA_PERFORADA` — Bandeja portacables perforada galvanizada
- **Referencia**: trastienda · kit78_tras_bandeja · **Estado**: APROBADO
- **Valores**: Standard · color #ffffff · rugosidad 0.5 · metalicidad 0.0 · relleno emisivo = textura · env 0.35
- **Textura**: bandeja_diff 1024×256 · **Escala**: según UV
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: 2º nivel · n2_bandeja_perf gris liso m1 (v100)
- **Recomendación**: 2º nivel → usar esta.

### `BANDEJA_REJILLA` — Bandeja de rejilla (malla de alambre)
- **Referencia**: trastienda · kit78_tras_malla / kit78_tras_alambre · **Estado**: APROBADO
- **Valores**: Standard · color #ffffff · rugosidad 0.4 · metalicidad 0.3 · relleno emisivo = textura · env 0.35
- **Textura**: malla_bandeja 512 (alfa) · **Escala**: según UV
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: edificio · bandeja_rejilla (rejilla_diff 2048); 2º nivel · n2_bandeja_rejilla blanco liso (v100)
- **Recomendación**: 2º nivel → usar esta.

### `INOX` — Acero inoxidable (pasamanos, mesones, remates)
- **Referencia**: trastienda · kit78_tras_inox / kit78_tras_inox_sat · **Estado**: APROBADO
- **Valores**: Standard · color #e5e6e7 · rugosidad 0.28 · metalicidad 1.0 · relleno emisivo #737474 · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: sí · **Sombra**: proyecta
- **Variantes que hoy difieren**: inox satinado #dadbdd r0,42; trastienda · tras_inox / tras_pasamanos #d5d9db r0,26 m0,5
- **Recomendación**: Dejar 2: INOX brillante y satinado; fundir tras_inox en el satinado.

### `ACERO_PINTADO_BLANCO` — Acero pintado blanco (barandas, estructura liviana)
- **Referencia**: trastienda · kit78_tras_baranda · **Estado**: APROBADO
- **Valores**: Standard · color #f3f3f1 · rugosidad 0.4 · metalicidad 0.1 · relleno emisivo #7b7b7a · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: edificio · acero_blanco (textura acero_pintado_diff); sala · baranda_tubo #d9dcde r0,2 m1 (cromado, no pintado); 2º nivel · n2_baranda #f1f1ef m0 (v100, casi igual)
- **Recomendación**: Baranda del 2º nivel → igualar exacto a esta.

### `ALUMINIO_NATURAL` — Aluminio natural (marcos de ventanas y puertas interiores)
- **Referencia**: trastienda · tras_carro_marco / tras_poste · **Estado**: REFERENCIA PROPUESTA
- **Valores**: Standard · color #aeb4b7 · rugosidad 0.4 · metalicidad 0.45 · relleno —
- **Textura**: ninguna · **Escala**: —
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: trastienda · tras_jaula_marco #a9aeb1; edificio · marco_aluminio #616165 (anodizado oscuro, exterior: es otro material); 2º nivel · n2_marco_alu #e1e2e5 m1 (v100, demasiado brillante)
- **Recomendación**: Marcos del 2º nivel → ALUMINIO_NATURAL.

### `ZOCALO_METALICO` — Guardapolvo / zócalo metálico
- **Referencia**: trastienda · kit78_tras_zocalo · **Estado**: APROBADO
- **Valores**: Standard · color #c4c7c7 · rugosidad 0.45 · metalicidad 0.85 · relleno emisivo #626363 · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: sí · **Sombra**: —
- **Variantes que hoy difieren**: 2º nivel · n2_guardapolvo #c4c5c8 m1 (v100, casi igual)
- **Recomendación**: Igualar exacto.

### `NARIZ_PELDANO` — Nariz amarilla de peldaños
- **Referencia**: trastienda · tras_nariz_esc · **Estado**: APROBADO (existe en trastienda)
- **Valores**: Standard · color #e3b81f · rugosidad 0.5 · metalicidad 0.0 · relleno como trastienda · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Recomendación**: —

### `TABLERO_METALICO` — Gabinetes eléctricos (tableros)
- **Referencia**: trastienda · tras_tabcam_cuerpo · **Estado**: APROBADO (existe en trastienda)
- **Valores**: Standard · color #c9cdcc · rugosidad 0.45 · metalicidad 0.4 · relleno como trastienda · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: leve · **Sombra**: recibe
- **Recomendación**: —

## Racks y estanterías

### `RACK_NARANJA` — Viga de rack pintada naranja
- **Referencia**: bodega · viga_naranja (rack, jaulas) · **Estado**: APROBADO
- **Valores**: Standard · color #f09a16 · rugosidad 0.4 · metalicidad 0.35 · relleno —
- **Textura**: ninguna · **Escala**: —
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: patio · tras_patio_rack_montante #d8641e (naranja rojizo distinto)
- **Recomendación**: Verificar con foto si el rack del patio es de otro color real; si no, unificar.

### `RACK_AZUL` — Montante de rack pintado azul
- **Referencia**: bodega · rack_azul · **Estado**: APROBADO
- **Valores**: Standard · color #1e4fb0 · rugosidad 0.35 · metalicidad 0.55 · relleno —
- **Textura**: ninguna · **Escala**: —
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: bodega · est_malla_azul #2350b8 (malla, cercano)
- **Recomendación**: Mantener.

## Varios

### `NEGRO_MATE` — Plástico/pintura negra mate
- **Referencia**: trastienda · tras_negro (tableros, manillas) · **Estado**: APROBADO
- **Valores**: Standard · color #1c1d1f · rugosidad 0.6 · metalicidad 0.0 · relleno —
- **Textura**: ninguna · **Escala**: —
- **Refleja**: no · **Sombra**: proyecta
- **Variantes que hoy difieren**: bodega · negro_mate #1a1c1e r0,75 (grúa); edificio · metal_negro #353538 m0,5; goma #111111 r0,9 (es otro material)
- **Recomendación**: Fundir negro_mate en NEGRO_MATE; dejar metal_negro y goma aparte.

### `PLASTICO_COLOR` — Plástico de pallets, jabas y bandejas
- **Referencia**: trastienda · kit78 (plastico_diff 2048 + normal) · **Estado**: APROBADO
- **Valores**: Standard · color según color · rugosidad 0.5 · metalicidad 0.0 · relleno emisivo = color
- **Textura**: plastico_diff/plastico_norm 2048 · **Escala**: según UV
- **Refleja**: leve · **Sombra**: proyecta
- **Variantes que hoy difieren**: bodega · pallet_azul #24579a, caja_azul #34598f (sin textura)
- **Recomendación**: A futuro, aplicar la textura del kit también en la bodega.

### `GOMA_NEGRA` — Huella de goma de peldaños
- **Referencia**: trastienda · goma · **Estado**: APROBADO (existe en trastienda)
- **Valores**: Standard · color #111111 · rugosidad 0.9 · metalicidad 0.0 · relleno — · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Recomendación**: —

### `PERSIANA_TELA` — Persianas de tela de las ventanas del pasillo
- **Referencia**: video del pasillo del 2º nivel · **Estado**: APROBADO (2026-12-04)
- **Valores**: Standard · color #eceae4 · rugosidad 0.9 · metalicidad 0.0 · relleno emisivo = color × 0,22 · env 0.35
- **Textura**: ninguna · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Recomendación**: —

## Vidrios

### `VIDRIO_INTERIOR` — Vidrio claro interior (caseta, oficinas, casino)
- **Referencia**: recepción · vidrio_caseta (oficina Gamma) · **Estado**: APROBADO
- **Valores**: Standard · color #c4d3d7 · rugosidad 0.05 · metalicidad 0.2 · relleno —
- **Textura**: ninguna · **Escala**: —
- **Refleja**: sí · **Sombra**: no proyecta
- **Variantes que hoy difieren**: sala · vidrio_sala (opaco con emisivo, puertas vaivén); exterior · vidrio_local #596569 op 0,28 (vitrina exterior: otro material); 2º nivel · n2_vidrio op 0,28 (v100)
- **Recomendación**: Casino y oficinas del 2º nivel → VIDRIO_INTERIOR (opacidad 0,45).

## Luces

### `LED_TUBO` — Tubo LED encendido
- **Referencia**: edificio · luminarias (techo) / tubos de trastienda y bodega · **Estado**: POR FIJAR
- **Valores**: Standard · color #ffffff · rugosidad 0.5 · metalicidad 0.0 · relleno emisivo blanco ≈ 2–3
- **Textura**: ninguna · **Escala**: —
- **Refleja**: — · **Sombra**: —
- **Variantes que hoy difieren**: exterior · led_alero ei 3; 2º nivel · n2_led ei 2,2 sin mapeo de tonos; v95 tubo apagado / titilando #8d9196
- **Recomendación**: Fijar un solo valor de intensidad para tubos interiores, tomado de la trastienda aprobada.

## Puertas

### `PUERTA_INTERIOR` — Puerta interior lisa gris claro
- **Referencia**: vestíbulo · tras_puerta_gris_claro · **Estado**: EXISTENTE
- **Valores**: Standard · color #9aa2a5 · rugosidad 0.5 · metalicidad 0.2 · relleno —
- **Textura**: ninguna · **Escala**: —
- **Refleja**: leve · **Sombra**: —
- **Variantes que hoy difieren**: sala · puerta_gris #5b6064; edificio · puerta_metal (textura acero_pintado); 2º nivel · n2_puerta #e7e7e5, n2_puerta_celosia, n2_puerta_franjas (canvas)
- **Recomendación**: Definir con fotos los 3–4 tipos reales de puerta y fijarlos aquí.

## Señalética

### `FRANJAS_SEGURIDAD` — Franjas de seguridad amarillo/negro
- **Referencia**: trastienda · kit78_tras_franjas · **Estado**: APROBADO (existe en trastienda)
- **Valores**: Standard · color #ffffff · rugosidad 0.6 · metalicidad 0.0 · relleno como trastienda · env 0.35
- **Textura**: franjas_diff (la misma de la trastienda) · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Recomendación**: —

### `PANEL_GRAFICA_PRIME` — Panel gráfico del pozo del ascensor (en la tienda real lleva otra marca)
- **Referencia**: marca PrimesMart · Vibrant Turquoise · **Estado**: APROBADO (2026-12-04, Cristian: turquesa de su marca)
- **Valores**: Standard · color #2A9D8F · rugosidad 0.5 · metalicidad 0.0 · relleno emisivo = color × 0,22 · env 0.35
- **Textura**: ninguna (logo PRIME plano opcional, #F7FFFD) · **Escala**: —
- **Refleja**: mate · **Sombra**: recibe
- **Recomendación**: Sin marcas reales; solo PrimesMart/PRIME.

## Diagnóstico del inventario

- v99: materiales_en_memoria 1222, visibles 1162, nombres_distintos 365, sin_nombre 746
- v100: materiales_en_memoria 1247, nuevos_2do_nivel 25
- modelos_de_sombreado_visibles_v100: Standard 670, Lambert 294, Basic 174, Physical 41

Ningún material existente cambió de valores entre v99 y v100. Las diferencias son los 25 materiales nuevos n2_* del 2º nivel, que se definieron sin consultar la trastienda.

### Problemas detectados
1. 6 blancos distintos para el mismo muro interior pintado.
2. La sala usa Lambert (sin rugosidad ni reflejos) y la trastienda/bodega usan Standard: un mismo material real responde distinto a la luz según la zona.
3. Relleno de luz por emisivo no uniforme: trastienda ≈ 0,22–0,5 × color, bodega sin relleno, 2º nivel ≈ 0,26.
4. El 2º nivel (v100) creó 25 materiales propios; al menos 11 tienen equivalente aprobado en la trastienda (muro, panel, galvanizado, bandejas, inox, baranda, aluminio, zócalo, vidrio, hormigón, LED).
5. Texturas dibujadas en el navegador (canvas) en piso de sala, piso del 2º nivel y puertas del 2º nivel: incumplen la regla de texturas fotográficas reales.
6. Mallas fusionadas (lote89) y 746 materiales sin nombre: no se pueden rastrear por nombre.
7. Materiales de vehículos (ATS) y personas quedan fuera de la biblioteca (son modelos importados con sus propios materiales).
