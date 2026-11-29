# Técnicas de artistas de escenarios (investigación 2026-11-29)

Resumen aplicado al proyecto (Blender por script + Three.js, GPU integrada, base 30 FPS). Los valores marcados SUPUESTO están por verificar.

1. Luz: todo horneado (GI + emisores) en lightmap con UV propio (uv1), margen 2–4 texels, atlas 1024/2048 con densidad pareja; bake DIFFUSE DIRECT+INDIRECT sin COLOR, margin 4–8 EXTEND, denoise OIDN. En Three.js: tex.channel=1, flipY=false, LinearSRGB, mat.lightMap; aoMap NoColorSpace. Móviles con LightProbeGrid (SUPUESTO 1 sonda cada 2–3 m). Tubos: emisivo alto + rect light en el horneado; algunos tubos más tenues (variación). Volúmenes de luz falsos aditivos.
2. Composición: 3 grupos de valor; luz no uniforme (zonas de sombra entre tubos); regla 70/30 de detalle; capas de profundidad; líneas guía con franjas, racks, tubos.
3. Materiales: densidad de texel única (SUPUESTO 256 px/m muros/piso, 512 px/m cercanos); romper repetición: texturas de baja variación → props/decales → escala UV → tinte macro → mezcla por altura/vertex color. Calibrar albedo contra la foto (concreto sRGB ~100–150, SUPUESTO). La rugosidad cuenta la historia.
4. Post: AgX + LUT; bloom umbral alto 0,3–0,6, viñeta ~0,3 (SUPUESTO); AO horneado > SSAO; FogExp2 tenue; DPR 1–1,5.
5. Kit modular: módulo 3 m, snap 1,5 m, subgrilla 0,25 m; adaptar al paso real de pilares/racks.
6. Errores "look IA": luz pareja, detalle uniforme, todo a la misma distancia, repetición, desgaste sin lógica, color sin calibrar, escala inconsistente.

Fuentes: Unreal lightmapping docs; Unity lightmap UV y "believable visuals"; three.js forum (lightmap uv1, colorspace, tone mapping, SSAO, ground fog); three.js LightProbeGrid; pmndrs/postprocessing; Unity blog atmospheric environments; 80.lv (lighting tweaks, environment production, modular hangar); ianlondon modular kit; artwod environment mistakes.
