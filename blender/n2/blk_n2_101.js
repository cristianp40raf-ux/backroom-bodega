  /* v101 · 2º nivel rehecho desde cero sobre v99 (v100 descartada). Modelo: Blender (Proyect 3D\n2\build_n2_v2.py → n2_v2.glb).
     Reglas: materiales SOLO de la biblioteca (docs/materiales.json v2) — se reutiliza la instancia que ya existe en la trastienda/cáscara;
     sin corte por volumen en shaders; se quitan solo objetos enteros listados o planos/triángulos listados; la trastienda no se toca bajo 3,2 m.
     · Escalera nueva pegada a la oficina Gamma (descanso en la esquina) y ascensor 630 kg separados ≥1 m; puertas del ascensor al norte en ambos niveles.
     · Muros de la cáscara (este y sur) reconstruidos con el MISMO material y solo las aberturas (ventanas, puerta del ascensor, llegada de la escalera).
     · Primera persona en el 2º nivel: se sube por la escalera o con el botón «2º nivel». Vista por las ventanas: techo con ductos a la altura del alféizar.
     Límite del 2º nivel: x −59,2..−46,4 · z 18,12..69,08 · sobre 3,4 m. */
  { const N2 = window.__n2 = { ok: false, err: null, quitados: [], colapsados: {}, materiales: {}, respaldo: [], avisos: [] };
    const T = THREE, FX0 = -59.2, FX1 = -46.4, FZ0 = 18.12, FZ1 = 69.08, YT = 3.21;
    const enHuella = (x, z, m = 0) => x > FX0 - m && x < FX1 + m && z > FZ0 - m && z < FZ1 + m;
    const ruta = o => { const p = []; let a = o; while (a) { p.push(a.name || '?'); a = a.parent; } return p.join('<'); };
    const hex = m => m && m.color ? '#' + m.color.getHexString() : '';
    const BIB = {   /* valores de la biblioteca v2 para lo que no existe aún en la escena */
      MURO_FRANJA_PRIME: { color: '#0F4C5C', roughness: .6, metalness: 0, rell: .22 },
      PANEL_GRAFICA_PRIME: { color: '#2A9D8F', roughness: .5, metalness: 0, rell: .22 },
      PERSIANA_TELA: { color: '#eceae4', roughness: .9, metalness: 0, rell: .22 },
      MURO_PINTURA_BLANCA: { color: '#e4e2dc', roughness: .9, metalness: 0, rell: .22 },
      PLASTICO_COLOR_ROJO: { color: '#b3261e', roughness: .5, metalness: 0, rell: .15 },
      PLASTICO_COLOR_BLANCO: { color: '#eeeeea', roughness: .5, metalness: 0, rell: .15 } };
    /* id → dónde está la instancia aprobada en la escena (nombre de malla o de material) */
    const FUENTE = { HORMIGON_LOSA: ['cielos_nivel2_3'], CASCARA_MURO: ['cielos_nivel2_8'], HORMIGON_PILAR: ['estructura_2', 'pilar_hormigon'],
      PANEL_FRIGORIFICO: ['kit78_tras_panel', 'tras_panel_camara'], GALVANIZADO_LISO: ['kit78_tras_galv'], BANDEJA_PERFORADA: ['kit78_tras_bandeja'],
      INOX: ['kit78_tras_inox'], ACERO_PINTADO_BLANCO: ['kit78_tras_baranda', 'tras_baranda_blanca'], ALUMINIO_NATURAL: ['tras_carro_marco', 'tras_poste'],
      ZOCALO_METALICO: ['kit78_tras_zocalo'], NEGRO_MATE: ['tras_negro'], VIDRIO_INTERIOR: ['vidrio_caseta'], LED_TUBO: ['tras_led_tubo', 'led_sala', 'tras_led'],
      PUERTA_INTERIOR: ['tras_puerta_gris_claro'], PISO_BALDOSA_GRANITICA: ['tras_piso', 'tras_piso_baldosa'], FRANJAS_SEGURIDAD: ['kit78_tras_franjas'],
      NARIZ_PELDANO: ['tras_nariz_esc'], GOMA_NEGRA: ['goma'], TABLERO_METALICO: ['tras_tabcam_cuerpo'], MURO_PINTURA_BLANCA: ['tras_pintura_blanca', 'nave_pintura_blanca'],
      CUBIERTA_EXISTENTE: ['cubiertas_1', 'chapa_techo'], PLASTICO_COLOR_ROJO: ['kit78_tras_plastico'], PLASTICO_COLOR_BLANCO: ['kit78_tras_plastico'] };
    let idxMalla = null, idxMat = null;
    const indices = () => { idxMalla = {}; idxMat = {}; __scene.traverse(o => { if (!o.isMesh || /^n2v2_/.test(o.name)) return; const m = Array.isArray(o.material) ? o.material[0] : o.material; if (!m || m.visible === false) return;
      if (!idxMalla[o.name]) idxMalla[o.name] = o; if (m.name && !idxMat[m.name]) idxMat[m.name] = { m, o }; }); };
    /* metros de UV por textura de la malla fuente (para que el hormigón, la pintura o el panel tengan la misma escala) */
    const uvPorMetro = o => { const g = o.geometry, P = g.attributes.position, U = g.attributes.uv; if (!U) return 1; const I = g.index, n = Math.min((I ? I.count : P.count) / 3, 60), r = [];
      const a = new T.Vector3(), b = new T.Vector3(), s = new T.Vector3(); o.getWorldScale(s); const k = (s.x + s.y + s.z) / 3;
      for (let t = 0; t < n; t++) { const i0 = I ? I.getX(t * 3) : t * 3, i1 = I ? I.getX(t * 3 + 1) : t * 3 + 1; a.fromBufferAttribute(P, i0); b.fromBufferAttribute(P, i1);
        const d = a.distanceTo(b) * k, du = Math.hypot(U.getX(i0) - U.getX(i1), U.getY(i0) - U.getY(i1)); if (d > .05 && du > 1e-4) r.push(du / d); }
      r.sort((x, y) => x - y); return r.length ? r[r.length >> 1] : 1; };
    /* copia fiel: mismos valores y MISMAS texturas (no se duplican), sin los añadidos de shader de su zona
       (la «pintura_blanca» de la trastienda, p. ej., descarta lo que queda sobre 3,2 m bajo el 2º nivel) */
    const copiaFiel = s => { const m = new T.MeshStandardMaterial({ name: s.name });
      for (const k of ['color', 'emissive']) if (s[k]) m[k].copy(s[k]);
      for (const k of ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'emissiveMap', 'alphaMap', 'bumpMap', 'envMap'])
        if (s[k] && !(s[k].channel > 0)) m[k] = s[k];
      for (const k of ['roughness', 'metalness', 'emissiveIntensity', 'side', 'transparent', 'opacity', 'alphaTest', 'envMapIntensity', 'flatShading', 'depthWrite', 'toneMapped', 'bumpScale'])
        if (s[k] !== undefined) m[k] = s[k];
      if (s.normalScale) m.normalScale.copy(s.normalScale); m.vertexColors = false; return m; };
    const MATS = {};
    function material(id) {
      if (MATS[id]) return MATS[id];
      let m = null, esc = 1, de = null;
      if (id === 'PISO_N2_PORCELANATO' || id === 'PISO_N2_PORCELANATO_DAMERO') {
        const L = new T.TextureLoader(), AN = Math.min(16, renderer.capabilities.getMaxAnisotropy());
        const tx = (f, c) => { const t = L.load('n2/' + f + '.webp?v=101'); t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = AN; if (c) t.colorSpace = T.SRGBColorSpace; return t; };
        const map = tx(id.endsWith('DAMERO') ? 'n2piso_dam_c' : 'n2piso_c', 1);
        m = new T.MeshStandardMaterial({ name: id, map, normalMap: tx('n2piso_n'), roughnessMap: tx('n2piso_r'), roughness: 1, metalness: 0, emissive: new T.Color(.07, .07, .07), emissiveMap: map, color: new T.Color(.9, .9, .9) });
        m.normalScale.set(.25, .25); esc = 1 / 3.6; de = 'nuevo (biblioteca v2, ambientCG Tiles139 CC0)'; }
      else {
        for (const k of FUENTE[id] || []) { const o = idxMalla[k]; if (o) { m = Array.isArray(o.material) ? o.material[0] : o.material; esc = m.map ? uvPorMetro(o) : 1; de = 'malla ' + k + ' · ' + m.name; break; }
          const e = idxMat[k]; if (e) { m = e.m; esc = m.map ? uvPorMetro(e.o) : 1; de = 'material ' + k; break; } }
        if (m && /^PLASTICO_COLOR_/.test(id)) { m = copiaFiel(m); m.name = id; m.color.set(BIB[id].color); de += ' (color de la biblioteca)'; }
        /* copia con los mismos valores y texturas (no un material nuevo): la instancia original tiene estados propios de su zona
           (p. ej. corte a 2,4 m de la maqueta en «pintura_blanca»). La cáscara sí comparte instancia para cortarse igual que su muro. */
        else if (m && id !== 'CASCARA_MURO') { m = copiaFiel(m);
          if (id === 'MURO_PINTURA_BLANCA') { m.emissive.copy(m.color).multiplyScalar(.16); m.emissiveMap = null; de += ' · relleno 0,16'; } }   /* sin luz horneada aquí: tapa de oficinas y muros no quedan negros */
        if (!m) { const b = BIB[id]; if (b) { m = new T.MeshStandardMaterial({ name: id, color: b.color, roughness: b.roughness, metalness: b.metalness }); m.emissive = new T.Color(b.color).multiplyScalar(b.rell); de = 'nuevo (biblioteca v2)'; }
          else { m = new T.MeshStandardMaterial({ name: id + '_FALTA', color: '#ff00ff' }); de = 'NO ENCONTRADO'; N2.avisos.push('material sin fuente: ' + id); } } }
      N2.materiales[id] = de + (esc !== 1 ? ' · uv×' + esc.toFixed(3) : '');
      return (MATS[id] = { m, esc });
    }
    /* ---------- 1) limpieza: objetos enteros listados (escalera y ascensor viejos, gráfica azul del ascensor viejo) ---------- */
    const QUITAR = [ ['#c9cccd', [-55.9, 0, 68.19, -52.03, 8.6, 68.29]], ['#c9cccd', [-55.9, 0, 70.63, -52.03, 8.6, 70.73]], ['#c9cccd', [-55.9, 0, 68.19, -55.8, 8.6, 70.73]],
      ['#c9cccd', [-52.13, 0, 68.19, -52.03, 8.6, 70.73]], ['#ffffff', [-55.68, 5.41, 70.77, -54.98, 5.59, 70.77]], ['#ffffff', [-52.13, 0, 70.73, -52.03, 3, 73.28]],
      ['#ffffff', [-55.9, 0, 70.73, -52.03, 3, 70.83]], ['#1c86d8', [-55.91, 3.05, 70.83, -55.9, 3.5, 73.18]], ['#1c86d8', [-55.93, .25, 70.83, -55.91, 2.75, 71.97]],
      ['#5bb547', [-55.94, .55, 70.95, -55.93, 1.55, 71.23]], ['#f26b2a', [-55.94, .55, 71.28, -55.93, 1.55, 71.56]], ['#f7c51e', [-55.94, .55, 71.61, -55.93, 1.55, 71.89]],
      ['#ffffff', [-55.94, 1.85, 70.95, -55.93, 2, 71.85]], ['#bfc4c7', [-55.78, .02, 69, -54.1, 5.15, 70.79]], ['#8d9295', [-55.88, 0, 69.01, -53.96, 5.32, 70.76]],
      ['#e8e8e3', [-55.9, 0, 70.73, -52.13, 2.97, 73.28]], ['#2a2c2f', [-55.9, .14, 70.73, -52.13, 3, 73.28]], ['#1c1d1f', [-56.02, .05, 63.95, -54.62, 4.3, 74.71]] ];
    const CAJA_GRIS = [[-52, 2.95, 65.32, -51.88, 7.4, 82.76], [-52, 2.95, 65.32, -38.68, 7.4, 65.44]];   /* muro alto #cdcfcc: se repone en tramos */
    const bbw = new T.Box3(), igual = (b, r, e = .06) => Math.abs(b.min.x - r[0]) < e && Math.abs(b.min.y - r[1]) < e && Math.abs(b.min.z - r[2]) < e && Math.abs(b.max.x - r[3]) < e && Math.abs(b.max.y - r[4]) < e && Math.abs(b.max.z - r[5]) < e;
    const ocultar = (o, por) => { N2.respaldo.push([o, o.visible]); o.visible = false; N2.quitados.push(por + ' · ' + ruta(o).slice(0, 60)); };
    function limpiar(G) {
      const tr = __scene.getObjectByName('trastienda_ext'); const cand = [], hechos = new Set();
      if (tr) tr.traverse(o => { if (o.isMesh && !o.isInstancedMesh) cand.push(o); });
      for (const o of cand) { o.updateMatrixWorld(true); if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); bbw.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld);
        const c = hex(Array.isArray(o.material) ? o.material[0] : o.material);
        const qi = QUITAR.findIndex(([h, r]) => h === c && igual(bbw, r)); if (qi >= 0) { ocultar(o, 'viejo'); hechos.add(qi); }
        else if (c === '#cdcfcc') { const k = CAJA_GRIS.findIndex(r => igual(bbw, r)); if (k < 0) continue; ocultar(o, 'muro alto (repuesto en tramos)');
          const m = Array.isArray(o.material) ? o.material[0] : o.material, add = (x0, x1, y0, y1, z0, z1, nm) => { const g = new T.BoxGeometry(x1 - x0, y1 - y0, z1 - z0); g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
            const M = new T.Mesh(g, m); M.name = nm; M.matrixAutoUpdate = false; G.add(M); return M; };
          if (k === 0) { add(-52, -51.88, 2.95, 3.2, 65.32, 69.08, 'n2v2_rep_muroalto_a1'); add(-52, -51.88, 2.95, 7.4, 73.4, 82.76, 'n2v2_rep_muroalto_a2'); }
          else { add(-52, -46.4, 2.95, 3.2, 65.32, 65.44, 'n2v2_rep_muroalto_b1'); N2.muroB = add(-46.4, -38.68, 2.95, 7.4, 65.32, 65.44, 'n2v2_rep_muroalto_b2'); } } }
      N2.noEncontrados = QUITAR.filter((q, i) => !hechos.has(i)).map(([h, r]) => { let mejor = null, dm = 1e9; for (const o of cand) { bbw.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld);
          const d = Math.abs(bbw.min.x - r[0]) + Math.abs(bbw.min.z - r[2]) + Math.abs(bbw.max.x - r[3]) + Math.abs(bbw.max.z - r[5]); if (d < dm) { dm = d; mejor = [o.name, hex(Array.isArray(o.material) ? o.material[0] : o.material), bbw.min.toArray().concat(bbw.max.toArray()).map(x => +x.toFixed(2)), o.visible]; } }
        return [h, r, mejor]; });
      /* cáscara: escalera y pozo viejos fuera; 4 planos (muro este y sur) se colapsan porque se reconstruyen con aberturas y el mismo material */
      for (const n of ['cielos_nivel2_9', 'cielos_nivel2_10', 'cielos_nivel2_11']) { const o = __scene.getObjectByName(n); if (o) ocultar(o, 'cáscara vieja'); }
      const colapsar = (o, cond, nom) => { const g = o.geometry; if (!g.index) return 0; o.updateMatrixWorld(true); const P = g.attributes.position, I = g.index, v = [0, 1, 2].map(() => new T.Vector3()); let n = 0;
        for (let t = 0; t < I.count; t += 3) { for (let j = 0; j < 3; j++) v[j].fromBufferAttribute(P, I.getX(t + j)).applyMatrix4(o.matrixWorld);
          if (cond(v)) { const k = I.getX(t); I.setX(t + 1, k); I.setX(t + 2, k); n++; } }
        if (n) { I.needsUpdate = true; N2.colapsados[nom || o.name] = (N2.colapsados[nom || o.name] || 0) + n; } return n; };
      const c8 = __scene.getObjectByName('cielos_nivel2_8');
      if (c8) colapsar(c8, v => v.every(q => q.y >= 3.39) && (v.every(q => Math.abs(q.x + 46.32) < .02 || Math.abs(q.x + 46.48) < .02) && v.every(q => q.z > 18.1 && q.z < 69.1) ||
        v.every(q => Math.abs(q.z - 69.08) < .02 || Math.abs(q.z - 68.92) < .02) && v.every(q => q.x > -59.25 && q.x < -46.35)), 'cascara muros este y sur');
      const c6 = __scene.getObjectByName('cielos_nivel2_6');
      if (c6) colapsar(c6, v => v.every(q => q.x > -53.3 && q.x < -53.2 && q.z > 69 && q.z < 71.5 && q.y > 2.5), 'colgador viejo de la escalera');
      /* lo que no es del techo (techo_ext tiene sus grupos que se esconden en el 2º nivel) y queda entero sobre la losa dentro de la huella: fuera */
      const NO = /^(cielos_nivel2_|muros_edificio_|n2v2_|estructura_|cubiertas|luminarias_|red_humeda_)/;
      __scene.traverse(o => { if (!o.isMesh || NO.test(o.name) || /techo_ext|n2v2/.test(ruta(o))) return; const m = Array.isArray(o.material) ? o.material[0] : o.material; if (!m || m.visible === false) return;
        o.updateMatrixWorld(true); if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
        if (o.isInstancedMesh) { const M = new T.Matrix4(), W = new T.Matrix4(), Z = new T.Matrix4().makeScale(0, 0, 0); let n = 0;
          for (let k = 0; k < o.count; k++) { o.getMatrixAt(k, M); W.multiplyMatrices(o.matrixWorld, M); bbw.copy(o.geometry.boundingBox).applyMatrix4(W);
            if (bbw.isEmpty() || bbw.min.y < YT || bbw.min.y > 7) continue; if (!(enHuella(bbw.min.x, bbw.min.z, .3) && enHuella(bbw.max.x, bbw.max.z, .3))) continue;
            o.setMatrixAt(k, Z); n++; }
          if (n) { o.instanceMatrix.needsUpdate = true; N2.colapsados[o.name + ' (instancias)'] = n; } return; }
        bbw.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld); if (bbw.max.y < YT || !enHuella((bbw.min.x + bbw.max.x) / 2, (bbw.min.z + bbw.max.z) / 2, 40)) return;
        if (bbw.max.x < FX0 || bbw.min.x > FX1 || bbw.max.z < FZ0 || bbw.min.z > FZ1) return;
        colapsar(o, v => v.every(q => q.y >= YT && enHuella(q.x, q.z, -.01)) && Math.min(v[0].y, v[1].y, v[2].y) < 7.0); });
    }
    /* ---------- 2) carga del modelo ---------- */
    let G = null, DAT = null, VISTA = [], LOSA = [];
    function armar(gl) {
      indices(); G = new T.Group(); G.name = 'n2v2'; __scene.add(G);
      const R = gl.scene; const ms = []; R.traverse(o => { if (o.isMesh) ms.push(o); });
      for (const o of ms) { const nm = (o.material && o.material.name || '').replace(/^vista_/, ''), vista = /^vista_/.test(o.material.name) || /vista_/.test(o.name);
        const { m, esc } = material(nm); if (esc !== 1 && o.geometry.attributes.uv) { const U = o.geometry.attributes.uv; for (let i = 0; i < U.count; i++) U.setXY(i, U.getX(i) * esc, U.getY(i) * esc); U.needsUpdate = true; }
        o.material = m; o.castShadow = false; o.receiveShadow = true; o.updateMatrixWorld(true); o.matrixAutoUpdate = false; o.name = 'n2v2_' + (vista ? 'vista_' : '') + nm;
        if (nm === 'VIDRIO_INTERIOR' || nm === 'LED_TUBO' || nm === 'PERSIANA_TELA') o.raycast = () => {};
        if (vista) { VISTA.push(o); o.visible = false; } if (nm === 'HORMIGON_LOSA') LOSA.push(o); }
      G.add(R);
      /* pilares de la fila oeste: ya existen (estructura_2, hasta 6,25 m); se prolongan hasta el cielo con su mismo material */
      const e2 = idxMalla['estructura_2'];
      if (e2) { e2.updateMatrixWorld(true); const P = e2.geometry.attributes.position, v = new T.Vector3(), cl = {};
        const L = [];
        for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(e2.matrixWorld); if (!enHuella(v.x, v.z, -.05) || v.y < 5.5) continue;
          let c = L.find(c => v.x > c[0] - .8 && v.x < c[2] + .8 && v.z > c[1] - .8 && v.z < c[3] + .8); if (!c) L.push(c = [v.x, v.z, v.x, v.z]);
          c[0] = Math.min(c[0], v.x); c[1] = Math.min(c[1], v.z); c[2] = Math.max(c[2], v.x); c[3] = Math.max(c[3], v.z); }
        L.forEach((c, i) => cl[i] = c);
        const pm = material('HORMIGON_PILAR').m; N2.pilaresOeste = 0;
        for (const c of Object.values(cl)) { if (c[2] - c[0] < .3 || c[3] - c[1] < .3) continue; c[0] -= .015; c[1] -= .015; c[2] += .015; c[3] += .015; const g = new T.BoxGeometry(c[2] - c[0], DAT.C + .01 - 3.4, c[3] - c[1]); g.translate((c[0] + c[2]) / 2, (3.4 + DAT.C + .01) / 2, (c[1] + c[3]) / 2);
          const M = new T.Mesh(g, pm); M.name = 'n2v2_pilar_oeste'; M.matrixAutoUpdate = false; M.updateMatrix(); G.add(M); DAT.cols.push([c[0], c[2], c[1], c[3]]); N2.pilaresOeste++; } }
      /* bandeja del tablero general: sube por el muro hasta el 2º nivel (se busca el tablero en la escena; si no está, se avisa) */
      /* el tablero general es el último gabinete de la fila «kit78_tras_ral» (muro oeste, junto a la cámara de panadería): se mide por sus vértices */
      let tab = null; const ral = idxMalla['kit78_tras_ral'];
      if (ral) { ral.updateMatrixWorld(true); const P = ral.geometry.attributes.position, v = new T.Vector3(), b = new T.Box3();
        for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(ral.matrixWorld); if (v.z > 66.3 && v.z < 69 && v.x > -59.2 && v.x < -58) b.expandByPoint(v); }
        if (!b.isEmpty()) tab = b; }
      if (tab) { const bp = material('BANDEJA_PERFORADA').m, ga = material('GALVANIZADO_LISO').m, ng = material('NEGRO_MATE').m, x0 = -59.0, zc = (tab.min.z + tab.max.z) / 2,
          y0 = tab.max.y, y1 = 3.4 + 3.08 + .3, add = (m, a, b, c, d, e, f, nm) => { const g = new T.BoxGeometry(b - a, d - c, f - e); g.translate((a + b) / 2, (c + d) / 2, (e + f) / 2); const M = new T.Mesh(g, m); M.name = nm; M.matrixAutoUpdate = false; M.updateMatrix(); G.add(M); };
        add(bp, x0, x0 + .012, y0, y1, zc - .15, zc + .15, 'n2v2_bandeja_tablero');            /* fondo */
        add(bp, x0, x0 + .08, y0, y1, zc - .15, zc - .138, 'n2v2_bandeja_tablero_a');           /* alas */
        add(bp, x0, x0 + .08, y0, y1, zc + .138, zc + .15, 'n2v2_bandeja_tablero_b');
        add(ng, x0 + .015, x0 + .06, y0, y1, zc - .1, zc + .1, 'n2v2_cables_tablero');            /* cables */
        for (let y = y0 + .35; y < y1; y += .6) add(ga, x0 - .005, x0 + .1, y, y + .03, zc - .2, zc + .2, 'n2v2_soporte_tablero');
        add(bp, x0, -48.9, y1, y1 + .012, zc - .15, zc + .15, 'n2v2_bandeja_tablero_h');          /* tramo horizontal sobre la sala de reuniones hasta la bandeja del pasillo */
        add(ng, x0 + .1, -48.95, y1 + .015, y1 + .05, zc - .1, zc + .1, 'n2v2_cables_tablero_h');
        N2.tablero = tab.min.toArray().concat(tab.max.toArray()).map(x => +x.toFixed(2)); }
      else N2.avisos.push('tablero general no encontrado (kit78_tras_ral): bandeja vertical pendiente');
      DAT.cols.push([-48.86, -48.74, 21.5, 27.1]);   /* muro de vidrio del casino (la puerta queda libre) */
      limpiar(G);
      /* los lotes v89 (piezas unidas de la trastienda) se arman ~50 s después de la carga: se repasa la lista hasta encontrarlos */
      let rep = 0; const rp = setInterval(() => { rep++; const tr = __scene.getObjectByName('trastienda_ext'); if (!tr || !N2.noEncontrados || !N2.noEncontrados.length || rep > 30) { clearInterval(rp); return; }
        const quedan = []; for (const q of N2.noEncontrados) { const [h, r] = q; let ok = false;
          tr.traverse(o => { if (ok || !o.isMesh || o.isInstancedMesh || !o.visible) return; o.updateMatrixWorld(true); if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); bbw.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld);
            if (hex(Array.isArray(o.material) ? o.material[0] : o.material) === h && igual(bbw, r)) { ocultar(o, 'viejo (lote v89)'); ok = true; } });
          if (!ok) quedan.push(q); }
        N2.noEncontrados = quedan; }, 5000);
      N2.ok = true;
    }
    /* ---------- 3) primera persona en el 2º nivel ---------- */
    const F = 3.4, RZ = .17, HU = .28, XL0 = -51.1 - 9 * HU, UX0 = -51.1, UX1 = -50.0, DZ0 = 72.2, LZ0 = 72.25, LZ1 = 73.27, ZT = DZ0 - 9 * HU;
    const ZONA_ESC = (x, z) => x > -55.95 && x < -49.9 && z > 68.9 && z < 73.27;
    /* altura del piso en la zona de la escalera (null = fuera de la zona) */
    function hEsc(x, z) {
      if (!ZONA_ESC(x, z)) return null;
      if (x >= UX0 && x <= UX1) { if (z >= DZ0) return 1.7; if (z >= ZT) return Math.min(F, 1.7 + RZ * Math.ceil((DZ0 - z) / HU)); return F; }
      if (z >= LZ0 && x >= XL0 && x < UX0) return Math.min(1.7, RZ * Math.ceil((x - XL0) / HU + .001));
      if (z < 69.1) return null; return 0; }
    const solidosEsc = [[-53.8, -52.2, 69.1, 71.1], [-50.0, -49.8, 68.9, 73.4], [-55.95, -49.8, 73.28, 73.5], [-55.95, -55.8, 70.78, 72.03]];
    let enN2 = false, hAct = 0;
    const choca = (L, x, z, r = .22) => L.some(([a, b, c, d]) => x > a - r && x < b + r && z > c - r && z < d + r);
    window.__n2b = (x, z) => {
      if (!N2.ok || !DAT) return undefined;
      if (window.__fx && __fx.FX && __fx.FX.view === 'maq') return undefined;
      const he = hEsc(x, z), enHu = enHuella(x, z, -.05) && z < 68.95;
      if (enN2) { const h = enHu ? F : he; if (h == null) return true; if (Math.abs(h - hAct) > .45) return true;
        if (enHu) return choca(DAT.cols, x, z); return choca(solidosEsc, x, z); }
      const C = window.__cam; if (!C || (C.position.y > 3.2 && hAct < .01)) return undefined;      /* elevador de tijera u otras vistas altas: lógica normal */
      if (he == null) return undefined; if (Math.abs(he - hAct) > .45) return true; return choca(solidosEsc, x, z); };
    function entrar(on) { if (on === enN2) return; enN2 = on; N2.enN2 = on; N2.gracia = performance.now() + 1500;   /* la cámara se mueve en el cuadro siguiente */
      const TE = __scene.getObjectByName('techo_ext');
      const grupos = TE ? ['G_Techo_Exterior', 'G_Estructura_Principal', 'G_Arriostramientos_MEP', 'G_Luminarias_Techo', 'G_Red_Humeda', 'cubiertas_inferior'].map(n => TE.getObjectByName(n)).filter(Boolean) : [];
      if (window.__sala && __sala.g) grupos.push(__sala.g); if (N2.muroB) grupos.push(N2.muroB);
      for (const n of ['sala', 'vehiculos_ext']) for (const g of __scene.children) if (g.name === n) grupos.push(g);
      if (on) { N2.guardado = grupos.map(g => [g, g.visible]); grupos.forEach(g => g.visible = false); VISTA.forEach(o => o.visible = true); }
      else { (N2.guardado || []).forEach(([g, v]) => g.visible = v); N2.guardado = null; VISTA.forEach(o => o.visible = false); ocultarAbajo(false); } }
    /* desde el pasillo y las salas del 2º nivel no se ve la trastienda (piso de por medio): se deja de dibujar; cerca de la escalera vuelve */
    let abajoOculto = false, abajoG = null;
    function ocultarAbajo(on) { if (on === abajoOculto) return; abajoOculto = on;
      if (on) { abajoG = __scene.children.filter(g => g.name === 'trastienda_ext' || g.name === 'kit78_tras_kit_v78').map(g => [g, g.visible]); abajoG.forEach(([g]) => g.visible = false); }
      else { (abajoG || []).forEach(([g, v]) => g.visible = v); abajoG = null; } }
    setInterval(() => { if (!N2.ok) return; const C = window.__cam; if (!C) return; const maq = window.__fx && __fx.FX && __fx.FX.view === 'maq';
      const sin = window.__techo && __techo.techo === false; for (const o of LOSA) o.visible = !(maq && sin) || enN2;   /* sin techo desde arriba: se ve el 2º nivel */
      if (maq) { if (enN2) entrar(false); return; }
      if (N2.gracia && performance.now() < N2.gracia) return;
      if (N2.ir) { const q = C.position; if (Math.hypot(q.x - N2.ir[0], q.z - N2.ir[1]) > .3 && performance.now() < N2.ir[2]) return; N2.ir = null; }   /* espera a que la cámara llegue al punto del botón */
      const p = C.position, he = hEsc(p.x, p.z), enHu = enHuella(p.x, p.z, -.05) && p.z < 68.95;
      if (enN2 && !enHu && he == null) { entrar(false); return; }             /* salió por otra vía (teletransporte, tour) */
      if (!enN2 && he == null) { hAct = 0; return; }
      const h = enN2 && enHu ? F : (he == null ? 0 : he);
      if (Math.abs(h - hAct) > .01 || Math.abs(p.y - (h + 1.65)) > .08) { hAct = h; __fp(p.x, p.z, C.rotation.y, C.rotation.x, h + 1.65); }
      if (!enN2 && h >= F - .01) entrar(true); else if (enN2 && he != null && he < 2.0) entrar(false);
      if (enN2) ocultarAbajo(p.z < 66.0); }, 50);
    /* «2º nivel»: botón en la barra de vista (junto a «Desde arriba» y «1ª persona») y otro junto al elevador */
    function irN2() { if (!N2.ok) { if (typeof toast === 'function') toast('El 2º nivel aún se está cargando'); return; }
      if (window.__fx && __fx.FX && __fx.FX.view === 'maq') __fx.setMaq(false);
      if (enN2) { hAct = 0; entrar(false); N2.ir = [-54.6, 71.7, performance.now() + 10000]; __fp(-54.6, 71.7, Math.PI / 2 * -1, 0, 1.65); if (typeof toast === 'function') toast('Bajaste a la trastienda, al pie de la escalera'); }
      else { hAct = F; N2.ir = [-47.6, 66.8, performance.now() + 10000]; __fp(-47.6, 66.8, 0, 0, F + 1.65); entrar(true); if (typeof toast === 'function') toast('2º nivel en 1ª persona: camina con W A S D o las flechas; el pasillo con ventanas sigue al norte. Para bajar, usa la escalera o este mismo botón'); } }
    N2.ir2 = irN2;
    const ponBotones = () => { let listo = true;
      const fp = document.getElementById('vFp');
      if (fp && !document.getElementById('vN2')) fp.insertAdjacentHTML('afterend', '<button class="ub" id="vN2" aria-pressed="false" title="Primera persona en el 2º nivel (descanso, pasillo, oficinas). Se sube y baja también por la escalera"><span class="lbl-v">2º nivel</span></button>');
      else if (!fp) listo = false;
      const b0 = document.getElementById('bElev');
      if (b0 && !document.getElementById('bN2')) b0.insertAdjacentHTML('afterend', '<button id="bN2" aria-pressed="false" title="Sube al 2º nivel en 1ª persona">2º nivel</button>');
      for (const id of ['vN2', 'bN2']) { const b = document.getElementById(id); if (b && !b.onclick) b.onclick = irN2; }
      return listo; };
    { const t = setInterval(() => { if (ponBotones()) clearInterval(t); }, 500); }
    setInterval(() => { for (const id of ['vN2', 'bN2']) { const b = document.getElementById(id); if (b) b.setAttribute('aria-pressed', !!enN2); }
      if (enN2) { const v = document.getElementById('navV'); if (v && v.textContent !== '2º nivel') v.textContent = '2º nivel'; } }, 400);
    const iv = setInterval(() => { if (!(window.__techo && __techo.ok && window.__sala && __sala.ok && window.__trasKit && __scene.getObjectByName('trastienda_ext'))) return; clearInterval(iv);
      Promise.all([fetch('n2/n2_v2_datos.json?v=101').then(r => r.json()), fetch('n2/n2_v2.json?v=101').then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })])
        .then(([d, j]) => { DAT = d; const t = atob(j.glb), u = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) u[i] = t.charCodeAt(i); return new Promise((ok, no) => new GLTFLoader().parse(u.buffer, '', ok, no)); })
        .then(armar).catch(e => { N2.err = String(e && e.stack || e).slice(0, 400); console.warn('n2 v101', e); }); }, 300); }
