# Técnicas de artistas de escenarios (investigación 2026-11-29)

Resumen aplicado al proyecto (Blender por script + Three.js, GPU integrada, base 30 FPS). Los valores marcados SUPUESTO están por verificar.

1. Luz: todo horneado (GI + emisores) en lightmap con UV propio (uv1), margen 2–4 texels, atlas 1024/2048 con densidad pareja; bake DIFFUSE DIRECT+INDIRECT sin COLOR, margin 4–8 EXTEND, denoise OIDN. En Three.js: tex.channel=1, flipY=false, LinearSRGB, mat.lightMap; aoMap NoColorSpace. Móviles con LightProbeGrid (SUPUESTO 1 sonda cada 2–3 m). Tubos: emisivo alto + rect light en el horneado; algunos tubos más tenues (variación). Volúmenes de luz falsos aditivos.
2. Composición: 3 grupos de valor; luz no uniforme (zonas de sombra entre tubos); regla 70/30 de detalle; capas de profundidad; líneas guía con franjas, racks, tubos.
3. Materiales: densidad de texel única (SUPUESTO 256 px/m muros/piso, 512 px/m cercanos); romper repetición: texturas de baja variación → props/decales → escala UV → tinte macro → mezcla por altura/vertex color. Calibrar albedo contra la foto (concreto sRGB ~100–150, SUPUESTO). La rugosidad cuenta la historia.
4. Post: AgX + LUT; bloom umbral alto 0,3–0,6, viñeta ~0,3 (SUPUESTO); AO horneado > SSAO; FogExp2 tenue; DPR 1–1,5.
5. Kit modular: módulo 3 m, snap 1,5 m, subgrilla 0,25 m; adaptar al paso real de pilares/racks.
6. Errores "look IA": luz pareja, detalle uniforme, todo a la misma distancia, repetición, desgaste sin lógica, color sin calibrar, escala inconsistente.

Fuentes: Unreal lightmapping docs; Unity lightmap UV y "believable visuals"; three.js forum (lightmap uv1, colorspace, tone mapping, SSAO, ground fog); three.js LightProbeGrid; pmndrs/postprocessing; Unity blog atmospheric environments; 80.lv (lighting tweaks, environment production, modular hangar); ianlondon modular kit; artwod environment mistakes.

## Reflejos del piso (investigación 2026-11-30)
- Mejor opción para este proyecto: sondas de reflexión por zona (cubemap con corrección de caja, "box-projected"), horneadas una vez al cargar, desenfocadas por rugosidad con PMREM. Cada zona refleja solo lo que ve su sonda: no atraviesa muros ni salas; racks tapan tubos. Costo por cuadro: una lectura de textura extra en el piso.
- Caja de la zona: X/Z hasta muros o caras de racks; Y hasta la altura de los tubos (no del techo). El punto de captura y todo el piso de la zona deben quedar dentro de la caja.
- Tubos HDR durante la captura (×6–10): la cámara cúbica solo ve geometría; sin esto el reflejo sale gris.
- Fresnel: el camino env de three (DFGApprox) ya considera la rugosidad (rasante: F≈0,25 con rugosidad 0,4). No usar Schlick puro a mano (llega a 1 y quema).
- Descartados: reflexión planar (re-render de la escena, −30/−50 % FPS SUPUESTO), SSR (los tubos quedan fuera de pantalla y el reflejo desaparece; ruido).
- Física: la mancha difusa bajo el tubo no se mueve (horneada); el reflejo especular sí se desliza al caminar, porque es la imagen del tubo vista en el piso. En terrazo semimate es una estela borrosa estirada hacia el observador.
- Terrazo: metalness 0, F0 0,04, rugosidad 0,35–0,5 (0,3 en la franja de tránsito pulida, 0,6–0,7 en bordes sucios). Sin clearcoat.
Fuentes: gist 0beqz box-projected env; drei useBoxProjectedEnv; foro three.js "parallax correction from environment maps" y "environment gets through walls"; Sébastien Lagarde, "Image-based lighting approaches and parallax-corrected cubemap".
