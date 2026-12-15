# v120 (prueba) — Backroom Recorrido

Copia exacta del artefacto «Backroom v120 prueba (luz horneada sí/no)» (versión 1797305755-251a, 2026-12-15).
No está aprobada; la aprobada es v103 en la raíz del repo.

- Abrir: https://cristianp40raf-ux.github.io/backroom-bodega/v120/
- Carga siempre por JSON (igual que el visor de claude.ai): en esta carpeta no hay `partes_v90.json`.
- Botón «Luz horneada SÍ/NO»: guarda `sinLuz120` en localStorage y recarga.
- Carpetas: `k113/` KTX2 en JSON + lightmaps, `k114/` transcodificador basis de three r186.1, `luz112/` y `luz115/` luz horneada, `n2/` 2º nivel, `veh/` vehículos.
- `techo_k_*` y `tras_k_*`: GLB con texturas KTX2, partidos en trozos de 15 MB.
- Detalle técnico: `../docs/CONTEXTO_INGENIERIA.md`.

## Diferencia con el artefacto (importante)
Los GLB con texturas KTX2 (`techo_k_0..6`, `tras_k_0..2`) y 4 texturas KTX2 grandes (`k113/lm_racks`, `lm_t_obj`, `piso_c_t39`, `piso_r_t39`) se generaron en un espacio de trabajo en la nube y no hay copia fuera del artefacto (archivos > 4 MB no se pudieron exportar). Por eso, **solo en GitHub Pages**, la línea 251 del index usa el modo WebP que ya existía en el código (`window.__KTX` falso en `*.github.io`):
- techo y trastienda cargan `techo_0..3.json` y `tras_0..1.json` (mismos modelos; las texturas son la fuente WebP de la que salieron las KTX2, idénticas a v112/v103);
- piso t39 en WebP; lightmaps de la bodega en KTX2 (piso, muros, techo) gracias a `__KTXlm`, y racks en WebP (falta `k113/lm_racks`);
- lightmaps KTX2 de trastienda y sala (luz115) donde existen; falta `lm_t_obj` (objetos de la trastienda), así que con «Luz horneada SÍ» esos objetos quedan sin horneado. Con «NO» no hay diferencia.
En el visor de claude.ai el index se comporta igual que el artefacto (KTX2).

## Qué compara el botón (verificado 2026-12-15)
«NO» solo salta el bloque luz115 (trastienda, recepción, sala). La luz horneada de la bodega (luz112, aprobada en v112), el lightmap del piso v94 y la oclusión de contacto ao92 siguen activos. Con NO, el bloque v118 lanza «deck sin horneado» (error recuperado; v119 aplica el deck igual).
