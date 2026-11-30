# v94 · Luz directa horneada del piso desde los tubos LED (se ejecuta en Blender por el MCP, tramos de <80 s).
# Física (fuente lambertiana hacia abajo, integrada a lo largo del tubo con N=6 muestras):
#   I0 = Φ/(N·π) por muestra (Φ estándar SUPUESTO: 1,2 m 1 800 lm · 1,3 m 1 950 lm · 1,5 m 2 400 lm; v95 pasa Φ por tubo)
#   E(P) = Σ I0·cos²θ / r²  (= I0·cos⁴θ / h² ; θ medido desde la vertical)  si la recta P→muestra no choca con geometría.
#   Radio de búsqueda 9 m (cos⁴ a 9 m es <2 %). Rejilla 520×440 (20 cm) sobre x −62..42, Blender y −85..3.
#   Oclusores = edif_geo.glb sin caras del piso y sin la bandeja de malla del kit (z 2,9–3,0, es de alambre abierto).
#   Tubos: 49 tras_led del simulador (tubos_v94.json). 17 del pasillo de cámaras tienen la placa de luminaria a 3,09 m
#   bajo el tubo de 4,4 m: ahí la fuente visible se toma a 3,06 m.
# Post (fuera de Blender): indirecta = 35 % del promedio local (σ 3 m) — SUPUESTO; Eref = percentil 75 de lo iluminado;
#   M = 0,55+0,45·clip(E/Eref)^0,8 → remapeado a piso 0,70; solo donde hay tubos conocidos (resto M=1);
#   ×2 bilineal, gauss 1 px, inversión vertical; ao_piso_v94 = ao_piso(v93) × M.
import math, time, numpy as np, mathutils
def lz_setup(ns, tubes, lm=1800., N=6):
    S = []; grid = {}
    for x, y, z, ax, ln in tubes:
        for k in range(N):
            t = (k + .5) / N - .5
            p = (x + t * ln, -z, y) if ax == 'x' else (x, -(z + t * ln), y)
            S.append(p); grid.setdefault((int(math.floor(p[0] / 3)), int(math.floor(p[1] / 3))), []).append(len(S) - 1)
    ns['lz_S'] = S; ns['lz_grid'] = grid; ns['lz_I0'] = lm / N / math.pi
    m = ns['lz_mask']; H, W = m.shape; m2 = m[:H // 2 * 2, :W // 2 * 2].reshape(H // 2, 2, W // 2, 2).any(axis=(1, 3))
    ns['lz_m2'] = m2; ns['lz_E'] = np.zeros(m2.shape, np.float32); ns['lz_row'] = 0
def lz_tramo(ns, seg=62):
    X0, X1, Y0, Y1 = -62., 42., -85., 3.; m2 = ns['lz_m2']; E = ns['lz_E']; H2, W2 = m2.shape; S = ns['lz_S']; G = ns['lz_grid']; I0 = ns['lz_I0']; bvh = ns['lz_bvh']
    t0 = time.time(); row = ns['lz_row']; V = mathutils.Vector; R2 = 81.
    while row < H2 and time.time() - t0 < seg:
        y = Y0 + (row + .5) / H2 * (Y1 - Y0); gy = int(math.floor(y / 3))
        for col in range(W2):
            if not m2[row, col]: continue
            x = X0 + (col + .5) / W2 * (X1 - X0); gx = int(math.floor(x / 3)); e = 0.; P = V((x, y, .02))
            for i in range(gx - 3, gx + 4):
                for j in range(gy - 3, gy + 4):
                    for s in G.get((i, j), ()):
                        sx, sy, sz = S[s]; dx = sx - x; dy = sy - y; dz = sz - .02; r2 = dx * dx + dy * dy + dz * dz
                        if r2 > R2 or dz <= 0: continue
                        r = math.sqrt(r2); c = dz / r; w = I0 * c * c / r2
                        if w < .15: continue
                        if bvh.ray_cast(P, V((dx / r, dy / r, dz / r)), r - .08)[0] is None: e += w
            E[row, col] = e
        row += 1
    ns['lz_row'] = row
    return row, H2
