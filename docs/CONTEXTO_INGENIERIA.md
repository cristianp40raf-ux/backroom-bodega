# Contexto de ingeniería — Backroom Bodega (v103 → v120)

Actualizado: 2026-12-15. Escrito para que cualquier persona o IA pueda continuar el proyecto sin el historial de chats.

## 1. Qué es
Simulador 3D web (Three.js) de un supermercado real en San Felipe, Chile, con marca ficticia PrimesMart/PRIME:
bodega (racks, grúa Raymond 7000, pasillos), trastienda con cámaras de frío, recepción con andenes y patio,
2º nivel (oficinas, casino), sala de ventas, calles alrededor (Pedro Molina, Cinco de Abril, Riquelme, O'Higgins),
camiones y operación simulada (turnos, pallets, clientes). Objetivo del dueño: mostrar a gerencia cómo las decisiones
impactan la operación y servir de entrenamiento; a futuro, portafolio y demos por zona.

## 2. Arquitectura
- Un solo `index.html` (~6 000 líneas, ~860 KB), módulo ES con importmap. Three **r186.1** en v120 (r160 en v103).
- Escena nocturna (21:00) con botón de día. Cámara «Desde arriba» (principal), «1ª persona» y menú «Ir a».
- Modelos: GLB empaquetados en base64 dentro de `.json`, partidos en trozos de ≤ 15 MB
  (el visor de artefactos de claude.ai admite 16 MiB por archivo y no sirve `.bin` ni `.ktx2`).
  - `techo_*.json` (edificio y techo), `tras_*.json` (kit de trastienda), `bodega_bin_0.json`, `sala_datos.json`,
    `pj_datos_*.json` (personas), `calles.json`, `n2/n2_v2.json` (2º nivel), `veh/*.json` (vehículos, v120).
- Historia de parches: el index acumula bloques versionados (v37 … v119) que se aplican por `setInterval`
  + `scene.traverse`, encadenan `onBeforeCompile`, colapsan triángulos («BZmesh») o usan materiales invisibles
  (INV/INV86). `lote89` une geometría fija ~50 s después de cargar (trastienda 977 → 403 mallas).
- Coordenadas: x → calle Riquelme, y arriba, z → O'Higgins. En Blender: X = x, Y = −z, Z = y.

## 3. Caminos de carga (importante)
| Dónde | Cómo carga | Notas |
|---|---|---|
| Visor claude.ai (artefacto) | Siempre JSON base64 | `window.__glbPartes` devuelve null fuera de `*.github.io`. |
| GitHub Pages raíz (v103) | Binario `partes_v90.json` + `.bin`; si falla, JSON | Más rápido; en v103 hubo 6 texturas que fallaban al decodificar en paralelo. |
| GitHub Pages `/v120/` | JSON, modo WebP (`__KTX` falso en github.io) | Los GLB KTX2 grandes no se pudieron exportar del artefacto; ver `v120/LEEME.md`. No copiar los `.bin` viejos a `/v120/`: cargarían modelos de v90. |
- v108: cada archivo se pide con huella de contenido `?v=<sha256[:10]>` (`window.__DV`, `__v()`), para que el caché no sirva datos viejos.
- v108: el 2º nivel espera `__trasKit.ok || __trasKit.err` (antes esperaba solo el inicio de la carga y a veces faltaba la bandeja del tablero).

## 4. Qué cambió de v103 a v120 (resumen; detalle en BITACORA_AJUSTES.md)
| Versión | Cambio |
|---|---|
| v104–v105 | Purga por regla: se eliminan solo mallas cuyo material es invisible (INV, 386 piezas). v104 había borrado piezas `visible=false` que se muestran después (pallet en horquillas de la grúa, marcadores, árboles) → corregido en v105. |
| v106 | Retiros pedidos: letrero azul de recepción (−55,91, 2,61, 76,48), cartel $9.990 (−19,75, 2,45, 11,83) con sus postes, y el CARBÓN alto (−4,33, 3,0, 13,79). |
| v107 | Armado en orden de los 3 GLB grandes solo en Pages; en claude.ai se arman en paralelo (31,4 s vs 36,7 s). |
| v108 | Versionado por contenido y arreglo de la carrera del 2º nivel. |
| v109–v112 | Luz horneada en Blender (Cycles CPU) de la bodega: piso, muros, racks, techo; lightmaps en `uv1`, `luz112/`. Triángulos que cruzan el borde de zona se cortan y guardan baricéntricas. v111: el material horneado se clona del material vigente en escena (no de `userData.matRT`) para no perder el reflejo del piso (sondas v96). |
| v113 | KTX2 UASTC (basisu 2.50, nivel 2, mipmaps) dentro de JSON base64 (`k113/`, `techo_k_*`, `tras_k_*`), transcodificador como archivo propio. 50/63 texturas pasan la prueba; las normales finas quedan en WebP. Sin cambio de FPS; baja memoria de video. |
| v114 | three r160 → r186.1: RoomEnvironment de r160 embebido, entorno como envMap por defecto de Standard/Physical, `PCFShadowMap`, transcodificador `k114/` de r186.1. Se descartó r187 (quita `textureCubeUV`, rompe sondas v96). |
| v115–v116 | Luz horneada en trastienda, recepción y sala (`luz115/`, exposición K por zona). |
| v117 | «Sala · 1ª persona» y «Patio · 1ª persona» en el menú «Ir a». |
| v118–v119 | Cielo: recepción pasa a deck; deck sin horneado en todo el local, misma instancia de material de v114; tramo bajo del 2º nivel intacto. |
| **v120 (esta carpeta)** | Botón «Luz horneada SÍ/NO» (`localStorage.sinLuz120`, recarga la página). Con NO, `window.__sinLuz` salta el bloque luz115 pero conserva el retiro de 2 tubos de x 36,6 y el deck de recepción. Motivo: vigas y cerchas con tonos distintos por zona (cada zona se horneó aparte con distinta luz/exposición). Decisión del dueño: quitar el horneado; falta su revisión y medir FPS. |

## 5. Problemas conocidos y abiertos
- Tonos de cielo/estructura distintos por zona cuando la luz horneada está activa (causa: horneado por zonas).
- FPS de v120 sin medir en el PC del dueño (requiere Chrome con la pestaña al frente y Blender cerrado).
- Peso: ~255 MB de datos en v120; el artefacto de claude.ai está al límite (256 MiB).
- Pendientes del dueño: patio, muros duplicados de la bodega base, modo «Marco», muro de sala blanco con yeso,
  aluminio en base de paneles de cámara, luces marcadas SUPUESTO (trastienda/sala).

## 6. Cómo probar sin pantalla (QA)
Carpeta `tools/qa/` (scripts en `.txt` porque el visor rechazaba `.py`/`.js` con `<`; renombrar al usar):
- Chrome SwiftShader con Playwright: `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`.
- Servidor `python -m http.server` por puerto; **nunca dos corridas en paralelo** (se cae por memoria). Timeout de captura 180 s.
- `harness.py` abre el simulador y espera la carga; `inventory2.js` inventaría mallas/materiales; `shots.py` toma capturas en vistas fijas; `versionar.py` agrega las huellas `?v=`; `purga105.js` / `retiros106.js` son los bloques de limpieza.
- Para reproducir el camino del visor: servir la carpeta sin `partes_v90.json`.

## 7. Herramientas y entorno del dueño
PC Windows, i5-7200U, Intel HD 620 (BC7 disponible), Chrome. Blender 5.2.3 con conector MCP; Cycles solo CPU
(piso de bodega 2048 px a 256 muestras ≈ 6 min). Archivos de Blender y horneados en su carpeta local `ProyectWeb 3D\secciones\` (no en el repo).

## 8. Dónde viven las cosas fuera del repo
- Artefactos de claude.ai: v103 original, copia de trabajo, prueba v120, «Herramientas QA», documento de auditoría (privados del dueño).
- Reglamento del proyecto web, guía de marca, fotos y editores HTML: solo en el PC del dueño.
