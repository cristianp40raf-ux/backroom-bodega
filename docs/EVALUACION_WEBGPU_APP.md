# Etapa 8 · Evaluación: WebGPU y app instalable (2026-11-29)

## WebGPU
- Three.js tiene `WebGPURenderer`, pero los materiales hechos a mano del simulador (onBeforeCompile en pisos, muros, techo, borde del barrio; ShaderMaterial del reflejo de tubos) no corren ahí: hay que reescribirlos en TSL (nodos). Es una migración grande y con riesgo de romper la lógica visual.
- Ganancia esperada en una gráfica integrada Intel: SUPUESTO moderada. El cuello hoy es la cantidad de píxeles y llamadas de dibujo, que ya se bajaron (v88–v91). WebGPU ayuda sobre todo con miles de llamadas de dibujo y cómputo en GPU, que este proyecto no usa.
- Recomendación: **no migrar ahora**. Reevaluar si se agrega física o simulación pesada en GPU, o si la medición en el PC de Cristian muestra que el CPU (llamadas de dibujo) es el límite.

## App instalable
| Opción | Peso | Rendimiento | Comentario |
|---|---|---|---|
| PWA (instalar desde Chrome/Edge) | 0 MB extra | igual al navegador | Ícono en el escritorio, ventana propia; sin servidor nuevo (GitHub Pages sirve). Puede guardar los archivos para usar sin internet. |
| Tauri | ~5–10 MB | igual a Edge (usa WebView2 del sistema) | Requiere compilar con Rust; instalador .exe. |
| Electron | ~150 MB+ | igual a Chrome | Trae su propio Chromium. |
- Ninguna sube los FPS: todas dibujan con el mismo WebGL del navegador.
- Recomendación: **PWA** si se quiere "como app" sin costo; Tauri solo si se necesita un .exe para repartir sin navegador.
