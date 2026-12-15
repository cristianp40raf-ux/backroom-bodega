# Instrucciones para cualquier IA que trabaje en este repositorio

Proyecto: simulador 3D web de la bodega, trastienda, recepción, 2º nivel y sala de un supermercado
(local real en San Felipe, Chile; marca ficticia **PrimesMart / PRIME**). Three.js en un solo `index.html`
más datos `.json` (GLB en base64) y texturas. Modelos y horneados hechos en Blender 5.2.

Antes de tocar nada, leer en este orden:
1. `docs/CONTEXTO_INGENIERIA.md` — arquitectura, caminos de carga, bloques, versiones v103→v120, cómo probar.
2. `docs/REGLAS.md` — reglas no negociables del dueño del proyecto.
3. `docs/LECCIONES.md` — errores que ya ocurrieron y cómo evitarlos.
4. `docs/MATERIALES.md` + `docs/materiales.json` — biblioteca única de materiales.
5. `docs/BITACORA_AJUSTES.md` — qué cambió en cada versión y por qué.

## Versiones en este repo
| Carpeta | Versión | Estado | GitHub Pages |
|---|---|---|---|
| `/` (raíz) | v103 | Última versión **aprobada** por el dueño. No modificar. | https://cristianp40raf-ux.github.io/backroom-bodega/ |
| `/v120/` | v120 (prueba) | Versión de trabajo más nueva: purga, KTX2, three r186.1, luz horneada con botón SÍ/NO. Pendiente de aprobación. | https://cristianp40raf-ux.github.io/backroom-bodega/v120/ |

## Reglas mínimas (detalle en docs/REGLAS.md)
- No modificar la versión aprobada; trabajar en una copia/carpeta nueva.
- No bajar la resolución ni la calidad de las texturas. Compresión GPU (KTX2 UASTC) solo con prueba PSNR ≥ 42 dB y SSIM ≥ 0,98 por textura y aprobación por zona.
- Materiales solo de la biblioteca; un material nuevo requiere aprobación.
- Sin marcas reales (solo PrimesMart/PRIME); personas solo como IDs.
- Nunca subir al repo: editores/planos HTML, fotos del local, la guía de marca.
- Lo no verificado se marca **SUPUESTO** / **NO VERIFICADO**. Demostrar en el navegador antes de decir que funciona.
- Quitar piezas en su origen, con inventario y preguntando antes. Base de rendimiento: 30 FPS en un PC con Intel HD 620.
