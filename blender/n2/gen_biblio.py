# Genera docs/materiales.json y docs/MATERIALES.md (biblioteca única de materiales del proyecto)
import json, collections, datetime
H = '2026-12-03'
# id, categoria, material real, referencia (zona/objeto), valores canónicos, textura, comportamiento, estado, variantes que difieren, recomendación
B = [
 dict(id='PISO_BALDOSA_GRANITICA', cat='Pisos', real='Baldosa granítica gris (medida de la palmeta: SUPUESTO, sin medir) (trastienda, recepción, vestíbulo, bodega)',
      ref='trastienda · tras_piso / tras_piso_baldosa', tipo='Standard', col='#959595', rough=1.0, metal=0.0,
      tex='piso_c_t39.webp (+ piso_n_t39 normal 0,22, piso_r_t39 rugosidad) · ambientCG Tiles039 CC0, desaturada', escala='repetición 1/3,6 (3,6 m por textura)',
      relleno='emisivo = textura × 0,22', env=0.3, refleja='sí: sondas por zona (v96, aprobado)', sombra='recibe', estado='APROBADO (v94–v97)',
      variantes=['bodega · nave_piso_baldosa: misma textura y valores, SIN relleno emisivo'],
      rec='Diferencia intencional o no: verificar con captura lado a lado antes de unificar (la bodega tiene sus propias luces horneadas).'),
 dict(id='PISO_PATIO_HORMIGON', cat='Pisos', real='Radier de hormigón del patio con juntas', ref='trastienda_ext · patio_piso + patio_piso_juntas',
      tipo='Standard', col='#e2e2de', rough=1.0, metal=0.0, tex='textura propia (embebida) + juntas dibujadas', escala='—', relleno='emisivo #141414', env=None,
      refleja='no', sombra='recibe', estado='EXISTENTE (patio con correcciones pendientes)', variantes=[], rec='Mantener.'),
 dict(id='PISO_SALA_TERRAZO', cat='Pisos', real='Piso de sala de ventas (terrazo claro)', ref='sala · sala_piso', tipo='Standard', col='#f4f4f1', rough=0.32, metal=0.02,
      tex='dibujada en el navegador (canvas) + normal', escala='repetición 0,833', relleno='emisivo #383836', env=None, refleja='sí (rugosidad baja)', sombra='recibe',
      estado='EXISTENTE', variantes=['sala_piso_textil (alfombra)'], rec='Mantener; a futuro reemplazar el canvas por textura fotográfica (regla de texturas reales).'),
 dict(id='PISO_N2_PORCELANATO', cat='Pisos', real='Porcelanato 60×60 gris claro del 2º nivel (foto del pasillo)', ref='2º nivel · n2_piso_ceramica (v100)',
      tipo='Standard', col='#ffffff', rough=0.32, metal=0.0, tex='PENDIENTE: hoy es canvas generado (incumple la regla de texturas fotográficas)', escala='baldosa 0,6 m',
      relleno='emisivo ≈ 0,2', env=0.35, refleja='debería: la foto muestra brillo y reflejo de las ventanas', sombra='recibe', estado='SUPUESTO',
      variantes=['n2_piso_damero (descanso, damero gris/beige)'], rec='Reemplazar por textura CC0 de porcelanato (ambientCG) calibrada contra la foto; incluir en sondas de reflejo.'),
 dict(id='MURO_PINTURA_BLANCA', cat='Muros y cielos', real='Muro interior pintado blanco', ref='bodega · nave_pintura_blanca / tras_pintura_blanca',
      tipo='Standard', col='#e4e2dc', rough=0.9, metal=0.0, tex='sin textura de color + normal propia', escala='—', relleno='emisivo #373735 × 0,45', env=1.0,
      refleja='mate', sombra='recibe', estado='REFERENCIA PROPUESTA',
      variantes=['trastienda · sala_muro_trastienda / sala_muro_bajo_n2 / sala_muro_bodega: Lambert + canvas (sin rugosidad ni reflejo)',
                 'trastienda · tras_blanco #eeefec r0,5 (objetos del kit, casilleros)',
                 'edificio · pintura_interior (textura 2048) r0,85', 'edificio · muro_bruto (textura 2048) r0,9',
                 'vestíbulo · tras_parante_blanco #e8e7e2 r0,6', '2º nivel · n2_muro_blanco #efefec r0,85 (v100)'],
      rec='6 blancos distintos para el mismo muro. Unificar al menos el 2º nivel ya mismo; los muros de la trastienda (Lambert) solo con capturas y tu aprobación, porque cambian algo aprobado. Pendiente real: muro de la sala visto desde la trastienda es blanco con parches de yeso.'),
 dict(id='MURO_FRANJA_AZUL', cat='Muros y cielos', real='Franja azul inferior de muros (1,2 m) del 2º nivel', ref='2º nivel · n2_muro_azul (v100)',
      tipo='Standard', col='#306fc4', rough=0.6, metal=0.0, tex='ninguna', escala='—', relleno='≈ 0,26', env=0.35, refleja='mate', sombra='recibe', estado='SUPUESTO',
      variantes=[], rec='Calibrar el color contra la foto del pasillo (se ve más oscuro, ≈ #1f4fae). Sin referencia previa en trastienda ni bodega.'),
 dict(id='HORMIGON_LOSA', cat='Hormigón', real='Losa / cielo de hormigón a la vista', ref='trastienda · hormigon_losa (cielos_nivel2_3)',
      tipo='Standard', col='#ffffff', rough=0.9, metal=0.0, tex='cielo_c34_c.webp + cielo_c34_n.webp · ambientCG Concrete034 CC0', escala='según UV del edificio',
      relleno='emisivo #7c7c7c', env=None, refleja='no', sombra='recibe', estado='APROBADO (v94)',
      variantes=['2º nivel · n2_hormigon #c4c4c0 SIN textura (estructura de la escalera, v100)', 'edificio · panel_hormigon (textura 2048, muros prefabricados)'],
      rec='La escalera del 2º nivel debe usar HORMIGON_LOSA (misma textura).'),
 dict(id='HORMIGON_PILAR', cat='Hormigón', real='Pilares de hormigón de la trastienda (suben al 2º nivel)', ref='trastienda · mallas fusionadas (lote89)',
      tipo='?', col='?', rough=None, metal=None, tex='?', escala='—', relleno='?', env=None, refleja='no', sombra='proyecta y recibe', estado='NO IDENTIFICADO',
      variantes=[], rec='Las mallas fusionadas pierden el nombre del material: identificar en la próxima sesión con captura y fijar aquí.'),
 dict(id='PANEL_FRIGORIFICO', cat='Paneles', real='Panel sándwich blanco de cámaras de frío', ref='trastienda · kit78_tras_panel / kit78_tras_techo_cam',
      tipo='Standard', col='#ffffff', rough=0.42, metal=0.05, tex='panel_limpio.webp (sin manchas ovaladas, v94) + normal', escala='según UV del kit',
      relleno='emisivo = textura × 0,3', env=0.35, refleja='leve', sombra='recibe', estado='APROBADO',
      variantes=['2º nivel · n2_panel_frigo #f3f3f2 sin textura (frigorífico del casino, v100)'], rec='Frigorífico del casino debe usar PANEL_FRIGORIFICO.'),
 dict(id='GALVANIZADO_LISO', cat='Metales', real='Acero galvanizado (piezas chicas: soportes, remates, perfiles)', ref='trastienda · kit78_tras_galv',
      tipo='Standard', col='#ced0ce', rough=0.38, metal=1.0, tex='ninguna', escala='—', relleno='emisivo #676867', env=0.35, refleja='sí (metal)', sombra='proyecta',
      estado='APROBADO', variantes=['kit78_tras_varilla #c4c7c8 r0,4 m0,9', 'kit78_tras_remate #dadddd', 'kit78_tras_bolardo #d4d7d7', 'edificio · acero_galv (textura galvanizado_diff, m0,15)', 'edificio · escalon_metal', '2º nivel · n2_varilla, n2_bandeja_perf (v100)'],
      rec='Varillas y colgadores del 2º nivel → GALVANIZADO_LISO. Las 4 variantes del kit son tan cercanas que se pueden fundir sin cambio visible.'),
 dict(id='BANDEJA_PERFORADA', cat='Metales', real='Bandeja portacables perforada galvanizada', ref='trastienda · kit78_tras_bandeja',
      tipo='Standard', col='#ffffff', rough=0.5, metal=0.0, tex='bandeja_diff 1024×256', escala='según UV', relleno='emisivo = textura', env=0.35, refleja='leve', sombra='proyecta',
      estado='APROBADO', variantes=['2º nivel · n2_bandeja_perf gris liso m1 (v100)'], rec='2º nivel → usar esta.'),
 dict(id='BANDEJA_REJILLA', cat='Metales', real='Bandeja de rejilla (malla de alambre)', ref='trastienda · kit78_tras_malla / kit78_tras_alambre',
      tipo='Standard', col='#ffffff', rough=0.4, metal=0.3, tex='malla_bandeja 512 (alfa)', escala='según UV', relleno='emisivo = textura', env=0.35, refleja='leve', sombra='proyecta',
      estado='APROBADO', variantes=['edificio · bandeja_rejilla (rejilla_diff 2048)', '2º nivel · n2_bandeja_rejilla blanco liso (v100)'], rec='2º nivel → usar esta.'),
 dict(id='INOX', cat='Metales', real='Acero inoxidable (pasamanos, mesones, remates)', ref='trastienda · kit78_tras_inox / kit78_tras_inox_sat',
      tipo='Standard', col='#e5e6e7', rough=0.28, metal=1.0, tex='ninguna', escala='—', relleno='emisivo #737474', env=0.35, refleja='sí', sombra='proyecta', estado='APROBADO',
      variantes=['inox satinado #dadbdd r0,42', 'trastienda · tras_inox / tras_pasamanos #d5d9db r0,26 m0,5'], rec='Dejar 2: INOX brillante y satinado; fundir tras_inox en el satinado.'),
 dict(id='ACERO_PINTADO_BLANCO', cat='Metales', real='Acero pintado blanco (barandas, estructura liviana)', ref='trastienda · kit78_tras_baranda',
      tipo='Standard', col='#f3f3f1', rough=0.4, metal=0.1, tex='ninguna', escala='—', relleno='emisivo #7b7b7a', env=0.35, refleja='leve', sombra='proyecta', estado='APROBADO',
      variantes=['edificio · acero_blanco (textura acero_pintado_diff)', 'sala · baranda_tubo #d9dcde r0,2 m1 (cromado, no pintado)', '2º nivel · n2_baranda #f1f1ef m0 (v100, casi igual)'],
      rec='Baranda del 2º nivel → igualar exacto a esta.'),
 dict(id='ALUMINIO_NATURAL', cat='Metales', real='Aluminio natural (marcos de ventanas y puertas interiores)', ref='trastienda · tras_carro_marco / tras_poste',
      tipo='Standard', col='#aeb4b7', rough=0.4, metal=0.45, tex='ninguna', escala='—', relleno='—', env=None, refleja='leve', sombra='proyecta', estado='REFERENCIA PROPUESTA',
      variantes=['trastienda · tras_jaula_marco #a9aeb1', 'edificio · marco_aluminio #616165 (anodizado oscuro, exterior: es otro material)', '2º nivel · n2_marco_alu #e1e2e5 m1 (v100, demasiado brillante)'],
      rec='Marcos del 2º nivel → ALUMINIO_NATURAL.'),
 dict(id='ZOCALO_METALICO', cat='Metales', real='Guardapolvo / zócalo metálico', ref='trastienda · kit78_tras_zocalo',
      tipo='Standard', col='#c4c7c7', rough=0.45, metal=0.85, tex='ninguna', escala='—', relleno='emisivo #626363', env=0.35, refleja='sí', sombra='—', estado='APROBADO',
      variantes=['2º nivel · n2_guardapolvo #c4c5c8 m1 (v100, casi igual)'], rec='Igualar exacto.'),
 dict(id='RACK_NARANJA', cat='Racks y estanterías', real='Viga de rack pintada naranja', ref='bodega · viga_naranja (rack, jaulas)',
      tipo='Standard', col='#f09a16', rough=0.4, metal=0.35, tex='ninguna', escala='—', relleno='—', env=None, refleja='leve', sombra='proyecta', estado='APROBADO',
      variantes=['patio · tras_patio_rack_montante #d8641e (naranja rojizo distinto)'], rec='Verificar con foto si el rack del patio es de otro color real; si no, unificar.'),
 dict(id='RACK_AZUL', cat='Racks y estanterías', real='Montante de rack pintado azul', ref='bodega · rack_azul', tipo='Standard', col='#1e4fb0', rough=0.35, metal=0.55,
      tex='ninguna', escala='—', relleno='—', env=None, refleja='leve', sombra='proyecta', estado='APROBADO', variantes=['bodega · est_malla_azul #2350b8 (malla, cercano)'], rec='Mantener.'),
 dict(id='NEGRO_MATE', cat='Varios', real='Plástico/pintura negra mate', ref='trastienda · tras_negro (tableros, manillas)', tipo='Standard', col='#1c1d1f', rough=0.6, metal=0.0,
      tex='ninguna', escala='—', relleno='—', env=None, refleja='no', sombra='proyecta', estado='APROBADO',
      variantes=['bodega · negro_mate #1a1c1e r0,75 (grúa)', 'edificio · metal_negro #353538 m0,5', 'goma #111111 r0,9 (es otro material)'], rec='Fundir negro_mate en NEGRO_MATE; dejar metal_negro y goma aparte.'),
 dict(id='VIDRIO_INTERIOR', cat='Vidrios', real='Vidrio claro interior (caseta, oficinas, casino)', ref='recepción · vidrio_caseta (oficina Gamma)',
      tipo='Standard', col='#c4d3d7', rough=0.05, metal=0.2, tex='ninguna', escala='—', relleno='—', env=None, refleja='sí', sombra='no proyecta', estado='APROBADO',
      variantes=['sala · vidrio_sala (opaco con emisivo, puertas vaivén)', 'exterior · vidrio_local #596569 op 0,28 (vitrina exterior: otro material)', '2º nivel · n2_vidrio op 0,28 (v100)'],
      rec='Casino y oficinas del 2º nivel → VIDRIO_INTERIOR (opacidad 0,45).'),
 dict(id='LED_TUBO', cat='Luces', real='Tubo LED encendido', ref='edificio · luminarias (techo) / tubos de trastienda y bodega',
      tipo='Standard', col='#ffffff', rough=0.5, metal=0.0, tex='ninguna', escala='—', relleno='emisivo blanco ≈ 2–3', env=None, refleja='—', sombra='—', estado='POR FIJAR',
      variantes=['exterior · led_alero ei 3', '2º nivel · n2_led ei 2,2 sin mapeo de tonos', 'v95 tubo apagado / titilando #8d9196'], rec='Fijar un solo valor de intensidad para tubos interiores, tomado de la trastienda aprobada.'),
 dict(id='PUERTA_INTERIOR', cat='Puertas', real='Puerta interior lisa gris claro', ref='vestíbulo · tras_puerta_gris_claro', tipo='Standard', col='#9aa2a5', rough=0.5, metal=0.2,
      tex='ninguna', escala='—', relleno='—', env=None, refleja='leve', sombra='—', estado='EXISTENTE',
      variantes=['sala · puerta_gris #5b6064', 'edificio · puerta_metal (textura acero_pintado)', '2º nivel · n2_puerta #e7e7e5, n2_puerta_celosia, n2_puerta_franjas (canvas)'],
      rec='Definir con fotos los 3–4 tipos reales de puerta y fijarlos aquí.'),
 dict(id='PLASTICO_COLOR', cat='Varios', real='Plástico de pallets, jabas y bandejas', ref='trastienda · kit78 (plastico_diff 2048 + normal)', tipo='Standard', col='según color', rough=0.5, metal=0.0,
      tex='plastico_diff/plastico_norm 2048', escala='según UV', relleno='emisivo = color', env=None, refleja='leve', sombra='proyecta', estado='APROBADO',
      variantes=['bodega · pallet_azul #24579a, caja_azul #34598f (sin textura)'], rec='A futuro, aplicar la textura del kit también en la bodega.'),
]
DIAG = {
 'inventario': {'v99': {'materiales_en_memoria': 1222, 'visibles': 1162, 'nombres_distintos': 365, 'sin_nombre': 746},
                'v100': {'materiales_en_memoria': 1247, 'nuevos_2do_nivel': 25},
                'modelos_de_sombreado_visibles_v100': {'Standard': 670, 'Lambert': 294, 'Basic': 174, 'Physical': 41}},
 'v99_vs_v100': 'Ningún material existente cambió de valores entre v99 y v100. Las diferencias son los 25 materiales nuevos n2_* del 2º nivel, que se definieron sin consultar la trastienda.',
 'problemas': [
   '6 blancos distintos para el mismo muro interior pintado.',
   'La sala usa Lambert (sin rugosidad ni reflejos) y la trastienda/bodega usan Standard: un mismo material real responde distinto a la luz según la zona.',
   'Relleno de luz por emisivo no uniforme: trastienda ≈ 0,22–0,5 × color, bodega sin relleno, 2º nivel ≈ 0,26.',
   'El 2º nivel (v100) creó 25 materiales propios; al menos 11 tienen equivalente aprobado en la trastienda (muro, panel, galvanizado, bandejas, inox, baranda, aluminio, zócalo, vidrio, hormigón, LED).',
   'Texturas dibujadas en el navegador (canvas) en piso de sala, piso del 2º nivel y puertas del 2º nivel: incumplen la regla de texturas fotográficas reales.',
   'Mallas fusionadas (lote89) y 746 materiales sin nombre: no se pueden rastrear por nombre.',
   'Materiales de vehículos (ATS) y personas quedan fuera de la biblioteca (son modelos importados con sus propios materiales).']}

# ---- v2 (2026-12-04): materiales del 2º nivel aprobados por Cristian ----
H = '2026-12-04'
def _get(i): return next(b for b in B if b['id'] == i)
_p = _get('PISO_N2_PORCELANATO')
_p.update(col='#ffffff', rough=0.3, tex='n2piso_c.webp (claro) / n2piso_dam_c.webp (damero del descanso) + n2piso_n normal 0,25 + n2piso_r rugosidad 0,22–0,47 · ambientCG Tiles139 CC0, desaturada 75 %, contraste local 55 %, calibrada a #d6cdc7 (claro) y #969192 (gris)',
          escala='6 × 6 baldosas de 0,6 m por textura (3,6 m)', relleno='emisivo = textura × 0,22 (igual que la trastienda)', refleja='sí: sondas de reflejo (como el piso de la trastienda)',
          estado='APROBADO (2026-12-04)', variantes=['damero gris/claro en el descanso frente a escalera y ascensor'], rec='Comparar con la foto del descanso en el QA de v101.')
_i = B.index(_get('MURO_FRANJA_AZUL'))
B[_i] = dict(id='MURO_FRANJA_PRIME', cat='Muros y cielos', real='Franja inferior de muros (1,2 m) del 2º nivel — en la tienda real es azul; en la simulación va en el color de la marca PrimesMart',
     ref='marca PrimesMart · Deep Petrol (muros estructurales)', tipo='Standard', col='#0F4C5C', rough=0.6, metal=0.0, tex='ninguna', escala='—',
     relleno='emisivo = color × 0,22', env=0.35, refleja='mate', sombra='recibe', estado='APROBADO (2026-12-04, Cristian: color de su marca, no azul real)', variantes=[],
     rec='Nunca azul saturado: la marca lo prohíbe.')
_n = lambda **k: B.append(dict(dict(tipo='Standard', escala='—', env=0.35, sombra='recibe', variantes=[], rec='—'), **k))
_n(id='FRANJAS_SEGURIDAD', cat='Señalética', real='Franjas de seguridad amarillo/negro', ref='trastienda · kit78_tras_franjas', col='#ffffff', rough=0.6, metal=0.0, tex='franjas_diff (la misma de la trastienda)', relleno='como trastienda', refleja='mate', estado='APROBADO (existe en trastienda)')
_n(id='NARIZ_PELDANO', cat='Metales', real='Nariz amarilla de peldaños', ref='trastienda · tras_nariz_esc', col='#e3b81f', rough=0.5, metal=0.0, tex='ninguna', relleno='como trastienda', refleja='mate', estado='APROBADO (existe en trastienda)')
_n(id='GOMA_NEGRA', cat='Varios', real='Huella de goma de peldaños', ref='trastienda · goma', col='#111111', rough=0.9, metal=0.0, tex='ninguna', relleno='—', refleja='mate', estado='APROBADO (existe en trastienda)')
_n(id='TABLERO_METALICO', cat='Metales', real='Gabinetes eléctricos (tableros)', ref='trastienda · tras_tabcam_cuerpo', col='#c9cdcc', rough=0.45, metal=0.4, tex='ninguna', relleno='como trastienda', refleja='leve', estado='APROBADO (existe en trastienda)')
_n(id='PERSIANA_TELA', cat='Varios', real='Persianas de tela de las ventanas del pasillo', ref='video del pasillo del 2º nivel', col='#eceae4', rough=0.9, metal=0.0, tex='ninguna', relleno='emisivo = color × 0,22', refleja='mate', estado='APROBADO (2026-12-04)')
_n(id='PANEL_GRAFICA_PRIME', cat='Señalética', real='Panel gráfico del pozo del ascensor (en la tienda real lleva otra marca)', ref='marca PrimesMart · Vibrant Turquoise', col='#2A9D8F', rough=0.5, metal=0.0, tex='ninguna (logo PRIME plano opcional, #F7FFFD)', relleno='emisivo = color × 0,22', refleja='mate', estado='APROBADO (2026-12-04, Cristian: turquesa de su marca)', rec='Sin marcas reales; solo PrimesMart/PRIME.')

json.dump({'version': 2, 'fecha': H, 'regla': 'Ningún bloque nuevo define materiales propios: usa un id de esta biblioteca o agrega uno nuevo con aprobación de Cristian.',
           'biblioteca': B, 'diagnostico': DIAG}, open('/home/claude/backroom-bodega/docs/materiales.json', 'w'), ensure_ascii=False, indent=1)
L = ['# Biblioteca de materiales — Backroom Bodega', '', f'Versión 2 · {H} · fuente: inventario automático de v99 y v100 en el simulador. Datos máquina: `docs/materiales.json`.', '',
     '## Regla', '- Ningún bloque nuevo inventa materiales. Usa un **id** de esta lista (mismos valores, misma textura).',
     '- Si un material no existe: se propone, Cristian lo aprueba y recién ahí se agrega aquí.',
     '- Cuando Cristian dice «pon hormigón aquí»: se usa la entrada de la lista; si hay más de una, se le muestran las opciones.',
     '- Referencia de calidad: **trastienda y bodega** (aprobadas). Lo nuevo se ajusta a ellas, no al revés.',
     '- Cambiar un material aprobado solo con captura antes/después y aprobación.', '',
     '## Qué controla cada valor', '- **Color / textura**: cómo se ve. **Rugosidad**: 0 = espejo, 1 = mate; decide cuánto refleja.',
     '- **Metalicidad**: 0 = pintura, plástico, hormigón; 1 = metal desnudo.',
     '- **Relleno emisivo**: luz falsa para que la escena nocturna no quede negra; debe ser parejo entre zonas.',
     '- **Sombras**: dependen de la forma y la luz, no del material (salvo vidrio y mallas).',
     '- **Reflejos del piso (sondas v96)**: dependen de la rugosidad del piso y del color de lo que lo rodea.', '']
cats = collections.OrderedDict()
for b in B: cats.setdefault(b['cat'], []).append(b)
for c, bs in cats.items():
    L += [f'## {c}', '']
    for b in bs:
        L.append(f"### `{b['id']}` — {b['real']}")
        L.append(f"- **Referencia**: {b['ref']} · **Estado**: {b['estado']}")
        L.append(f"- **Valores**: {b['tipo']} · color {b['col']} · rugosidad {b['rough']} · metalicidad {b['metal']} · relleno {b['relleno']}" + (f" · env {b['env']}" if b['env'] is not None else ''))
        L.append(f"- **Textura**: {b['tex']} · **Escala**: {b['escala']}")
        L.append(f"- **Refleja**: {b['refleja']} · **Sombra**: {b['sombra']}")
        if b['variantes']: L.append('- **Variantes que hoy difieren**: ' + '; '.join(b['variantes']))
        L.append(f"- **Recomendación**: {b['rec']}")
        L.append('')
L += ['## Diagnóstico del inventario', '']
for k, v in DIAG['inventario'].items(): L.append(f'- {k}: ' + ', '.join(f'{a} {b}' for a, b in v.items()))
L += ['', DIAG['v99_vs_v100'], '', '### Problemas detectados'] + [f'{i+1}. {p}' for i, p in enumerate(DIAG['problemas'])]
open('/home/claude/backroom-bodega/docs/MATERIALES.md', 'w').write('\n'.join(L) + '\n')
print(len(B), 'entradas')
