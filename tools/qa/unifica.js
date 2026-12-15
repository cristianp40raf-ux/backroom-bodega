(modo) => {
  const S = window.__scene, R = window.__ren, P = R.properties; S.updateMatrixWorld(true);
  const V = S.position.constructor;
  // zona bodega = caja del piso de la nave (modelo base)
  let caja = null; S.traverse(o => { if (o.isMesh && /^nave_piso/.test(o.name)) { const g = o.geometry; if (!g.boundingBox) g.computeBoundingBox(); const b = g.boundingBox.clone().applyMatrix4(o.matrixWorld); caja = caja ? caja.union(b) : b; } });
  if (!caja) return { err: 'sin nave_piso' };
  const enZona = o => { const g = o.geometry; if (!g || !g.attributes.position) return false; if (!g.boundingSphere) g.computeBoundingSphere(); const c = g.boundingSphere.center.clone().applyMatrix4(o.matrixWorld); return c.x >= caja.min.x - .05 && c.x <= caja.max.x + .05 && c.z >= caja.min.z - .05 && c.z <= caja.max.z + .05; };
  R.compile(S, window.__cam);
  const iid = new Map(), I = x => { if (!x) return 0; if (!iid.has(x)) iid.set(x, iid.size + 1); return iid.get(x); };
  const tsig = t => [I(t.image), t.repeat.x, t.repeat.y, t.offset.x, t.offset.y, t.rotation, t.wrapS, t.wrapT, t.colorSpace, t.channel, t.flipY, t.anisotropy].join(':');
  const val = v => { if (v == null) return 'n'; if (typeof v !== 'object') return String(v); if (v.isTexture) return 'T' + tsig(v); if (v.isColor) return 'c' + v.getHexString(); if (v.isVector2 || v.isVector3 || v.isVector4) return 'v' + v.toArray().map(x => +x.toFixed(5)).join(','); if (v.isMatrix3 || v.isMatrix4) return 'm' + v.elements.map(x => +x.toFixed(5)).join(','); if (Array.isArray(v)) return '[' + v.map(val).join(';') + ']'; return 'o' + I(v); };
  const SKIP = new Set(['uuid', 'id', 'version', 'needsUpdate', 'userData', 'onBeforeCompile', 'customProgramCacheKey']);
  const sig = m => { const pr = P.get(m), prog = pr.currentProgram; if (!prog) return null;
    const o = [m.type, m.name, JSON.stringify(m.userData || {}), 'P' + I(prog)];
    for (const k of Object.keys(m).sort()) { if (SKIP.has(k) || k[0] === '_') continue; const v = m[k]; if (typeof v === 'function') continue; o.push(k + '=' + val(v)); }
    const U = pr.uniforms || {}; for (const k of Object.keys(U).sort()) o.push('u.' + k + '=' + val(U[k] && U[k].value));
    return o.join('|'); };
  const lista = new Map(); // material -> [mesh]
  S.traverse(o => { if (!o.isMesh || !o.material || Array.isArray(o.material) || (modo !== 'todo' && !enZona(o))) return; let L = lista.get(o.material); if (!L) lista.set(o.material, L = []); L.push(o); });
  const grupos = new Map(); let sinProg = 0;
  for (const [m, L] of lista) { const s = sig(m); if (!s) { sinProg++; continue; } if (!grupos.has(s)) grupos.set(s, []); grupos.get(s).push([m, L]); }
  const out = { zona: [caja.min.x, caja.min.z, caja.max.x, caja.max.z].map(x => +x.toFixed(2)), materialesZona: lista.size, sinCompilar: sinProg, firmas: grupos.size, fusionables: 0, mallas: 0, ejemplos: [] };
  const flojo = new Map(); for (const [m, L] of lista) { const k = [m.type, m.color ? m.color.getHexString() : '', m.roughness, m.metalness, m.map ? I(m.map.image) : 0].join('|'); if (!flojo.has(k)) flojo.set(k, []); flojo.get(k).push(m); }
  out.gruposFlojos = []; for (const [k, M] of flojo) if (M.length > 1) { const sg = M.map(m => sig(m).split('|')); const dif = new Set(); for (let i = 0; i < sg[0].length; i++) if (sg.some(x => x[i] !== sg[0][i])) dif.add((sg[0][i] || '').split('=')[0].slice(0, 30)); out.gruposFlojos.push({ k, n: M.length, nombres: [...new Set(M.map(m => m.name))].slice(0, 4), difieren: [...dif].slice(0, 12) }); }
  const raiz = o => { let t = o; while (t.parent && t.parent !== S) t = t.parent; return t.name || t.type; };
  out.porRaiz = {}; for (const G of grupos.values()) { const rs = new Set(G.flatMap(([m, L]) => L.map(raiz))); const k = [...rs].sort().join('+'); const e = out.porRaiz[k] = out.porRaiz[k] || { materiales: 0, fusionables: 0 }; e.materiales += G.length; e.fusionables += G.length - 1; }
  for (const G of grupos.values()) if (G.length > 1) { out.fusionables += G.length - 1; if (out.ejemplos.length < 25) out.ejemplos.push([G.length, G[0][0].name || G[0][0].type]); }
  if (modo === 'aplicar') { const usados = new Set(); S.traverse(o => { if (o.material) for (const m of [].concat(o.material)) usados.add(m); });
    for (const G of grupos.values()) { if (G.length < 2) continue; const [m0] = G[0]; for (let i = 1; i < G.length; i++) { const [m, L] = G[i]; for (const o of L) { o.material = m0; out.mallas++; } } }
    const quedan = new Set(); S.traverse(o => { if (o.material) for (const m of [].concat(o.material)) quedan.add(m); });
    let disp = 0; for (const m of usados) if (!quedan.has(m)) { m.dispose(); disp++; } out.liberados = disp; window.__unifica107 = out; }
  return out;
}
