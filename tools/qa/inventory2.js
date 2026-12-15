() => {
  const S = window.__scene, cam = window.__cam; const THREE_ = S.constructor; 
  const out = []; const v=[0,0,0];
  const det = m => { const e=m.elements; return e[0]*(e[5]*e[10]-e[6]*e[9]) - e[1]*(e[4]*e[10]-e[6]*e[8]) + e[2]*(e[4]*e[9]-e[5]*e[8]); };
  const path = o => { const a=[]; let p=o; while(p && p!==S){ a.push(p.name||p.type); p=p.parent;} return a.reverse(); };
  const effVis = o => { let p=o; while(p){ if(!p.visible) return false; p=p.parent;} return true; };
  const hiddenBy = o => { let p=o; while(p && p!==S){ if(!p.visible) return p===o?'self':'ancestro:'+(p.name||p.type); p=p.parent;} return null; };
  S.updateMatrixWorld(true);
  let id=0; const key=o=>{const g=o.geometry;if(!g.boundingBox)g.computeBoundingBox();const c=g.boundingBox.getCenter(new o.position.constructor()).applyMatrix4(o.matrixWorld);const P=g.attributes.position;return (o.parent&&o.parent.name||'')+'/'+o.name+'|'+(P?P.count:0)+'|'+c.x.toFixed(1)+','+c.y.toFixed(1)+','+c.z.toFixed(1);};
  S.traverse(o => {
    if (!(o.isMesh || o.isLine || o.isPoints || o.isSprite)) return;
    const g = o.geometry, mats = Array.isArray(o.material)?o.material:[o.material];
    const P = g && g.attributes.position; const idx = g && g.index;
    const nTri = P ? ((idx?idx.count:P.count)/3)|0 : 0;
    let degen = 0;
    if (P && o.isMesh && nTri < 3e6) {
      const a=P.array, st=P.itemSize, I=idx?idx.array:null;
      if (!P.isInterleavedBufferAttribute) for (let t=0;t<nTri;t++){
        const i0=(I?I[t*3]:t*3)*st, i1=(I?I[t*3+1]:t*3+1)*st, i2=(I?I[t*3+2]:t*3+2)*st;
        const ux=a[i1]-a[i0], uy=a[i1+1]-a[i0+1], uz=a[i1+2]-a[i0+2], vx=a[i2]-a[i0], vy=a[i2+1]-a[i0+1], vz=a[i2+2]-a[i0+2];
        const cx=uy*vz-uz*vy, cy=uz*vx-ux*vz, cz=ux*vy-uy*vx;
        if (cx*cx+cy*cy+cz*cz < 1e-14) degen++;
      }
    }
    let instZero=0, instCount=null, instMax=null;
    if (o.isInstancedMesh) { instCount=o.count; instMax=o.instanceMatrix.count; const e=o.instanceMatrix.array;
      for (let i=0;i<o.count;i++){ const b=i*16; const sx=e[b]*e[b]+e[b+1]*e[b+1]+e[b+2]*e[b+2]; const sy=e[b+4]*e[b+4]+e[b+5]*e[b+5]+e[b+6]*e[b+6]; if (sx<1e-10||sy<1e-10) instZero++; } }
    const bb = g && (g.boundingBox || (g.computeBoundingBox(), g.boundingBox));
    let wb=null; if (bb && isFinite(bb.min.x)) { const b=bb.clone().applyMatrix4(o.matrixWorld); wb=[b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z].map(x=>+x.toFixed(2)); }
    const bytes = g ? Object.values(g.attributes).reduce((s,a)=>s+(a.array?a.array.byteLength:0),0)+(idx?idx.array.byteLength:0) : 0;
    out.push({ key:key(o), id:id++, uuid:o.uuid, name:o.name, type:o.type, path:path(o).slice(0,4).join(' / '), root:path(o)[0],
      vis:o.visible, eff:effVis(o), hid:hiddenBy(o), matVis: mats.every(m=>m && m.visible!==false), op: Math.min(...mats.map(m=>m?(m.transparent?m.opacity:1):1)),
      cw: mats.every(m=>m && m.colorWrite!==false), layers: o.layers.mask, camLayers: cam? (o.layers.mask & cam.layers.mask)!==0 : null,
      det: +det(o.matrixWorld).toExponential(2), dr: g? g.drawRange.count : null, tri:nTri, degen, instCount, instMax, instZero,
      mats: mats.map(m=>m?(m.name||m.type):'null').slice(0,4), bytes, wb });
  });
  return out;
}
