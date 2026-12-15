# Lecciones del proyecto (errores, aciertos y métodos correctos)

Registro pedido por Cristian el 2026-12-08. Leer al empezar cada sesión, junto con la bitácora, la biblioteca de materiales y el skill blender-arte-bodega.

## Errores (no repetir)
| Fecha | Error | Causa | Regla que lo evita |
|---|---|---|---|
| 2026-12-03 | v100: cambié materiales aprobados y aparecieron escaleras y ascensores duplicados; un corte por volumen en shader abrió el cielo de la trastienda | materiales inventados; ocultar por caja aproximada; corte en shader | biblioteca de materiales; quitar por lista; nada de cortes por volumen |
| 2026-12-04 | v101: los muros blancos nuevos no se veían | reutilicé la instancia «pintura_blanca» de la trastienda, que tiene ajustes propios de su zona | copia fiel de valores y texturas; probar la instancia antes de usarla |
| 2026-12-04 | v101: el botón «2º nivel» quedó escondido en un panel oculto | no miré la interfaz como la ve Cristian | probar con la interfaz visible, no solo con capturas sin paneles |
| 2026-12-08 | v101: siguieron 18 narices y 31 barandas de la escalera v58 flotando | busqué piezas viejas por color y medidas; las copias instanciadas no entraron; nunca miré desde la recepción | quitar en el origen (filas del plano del generador); QA desde todos los accesos de la zona |
| 2026-12-08 | v101: saqué el ascensor de su estructura original; quedó el hueco y la sombra horneada | diseñé por interpretación propia | respetar la estructura existente y la luz horneada; preguntar antes de mover algo estructural |
| 2026-12-08 | Retiré los muros del pozo y de la caja de la escalera sin reponerlos | no hice un recuento de lo retirado | todo objeto retirado se anota y se repone o se justifica |
| 2026-12-08 | Subí los editores HTML al repo público | olvidé la regla | los editores se trabajan solo en local (carpeta de Cristian / outputs) |
| 2026-12-08 | Volví a preguntar por la escalera, que ya estaba resuelta | perdí contexto tras resumir | leer memoria y este archivo antes de preguntar |
| 2026-12-08 | v102 (detectado en QA, no publicado): al quitar la escalera v58 en su origen, las narices nuevas quedaron magenta | el material «NARIZ_PELDANO» tomaba su instancia de la escalera vieja | al quitar algo, revisar qué materiales lo usan como fuente; cada id debe tener respaldo con los valores de la biblioteca |
| 2026-12-08 | v102 (QA, no publicado): quedó una puerta metálica oscura del ascensor v59 junto a la nueva | el generador arma las puertas en un ciclo aparte; quitar la zona no quita su puerta | al quitar una zona del plano, buscar también sus puertas, letreros, colisiones y sombreado por zona |
| 2026-12-08 | v102 (QA, no publicado): al vaciar la lista QUITAR volvió una franja azul alta sobre la escalera | la franja venía de la caseta Gamma, no de la escalera v58; supuse el origen de cada entrada sin comprobarlo | antes de borrar una entrada de una lista de limpieza, comprobar su origen con el inventario (comparar v101b y v102 en la misma zona) |
| 2026-12-08 | v102 publicada: dije que estaba probada, pero solo la probé en local con la carga en binario (la de GitHub Pages); el artefacto de claude.ai carga por otro camino (JSON, ~200 MB) y no lo abrí | confundí "probado en local" con "probado donde lo abre Cristian" | después de publicar, abrir el artefacto publicado (o reproducir su camino de carga: servidor sin partes_v90.json) y medir hasta el 2º nivel; decir explícitamente qué entorno se probó |

## Aciertos (repetir)
- Revertir a la versión aprobada (v99) antes de rehacer, con respaldo.
- Biblioteca de materiales única (docs/MATERIALES.md, materiales.json) y aprobación de materiales nuevos antes de construir.
- Inventario medido en el simulador (headless) antes de tocar una zona; comparación lado a lado con la versión anterior en las mismas vistas.
- Reconstruir planos de la cáscara con el mismo material y solo las aberturas.
- Medir rendimiento (llamadas de dibujo, programas) antes y después.
- Bitácora de cada versión y respaldo de cada publicada.
- v103: para decidir recortes, marcar cada pieza con color y letra sobre una captura del simulador y mostrar vistas previas de cada opción antes de tocar nada (Cristian no entendía las piezas solo por texto).
- v103: identificar piezas por triángulos dentro de una caja (no por la caja del objeto): así apareció el pasamanos escondido dentro de una pieza grande del techo.
- v102: agrandar el pozo a la huella original (x -55,9..-52,03, z 68,19..71,1) sin mover el ascensor aprobado: tapa el hueco y la sombra horneada.
- v102: quitar la escalera v58 y el ascensor v59 en su origen (2 líneas en el generador): 0 piezas viejas, en vez de 49 flotando.

## Métodos correctos
1. Antes de tocar una zona: inventario de todo lo que hay en ella y de qué origen viene (modelo del techo, modelo de la trastienda, generador del plano v57–v59, kit v78, lotes v89, bloques posteriores).
2. Quitar en el origen (dato del plano o del generador), no ocultar encima. Si hay que ocultar, por nombre y con lista escrita de lo retirado y lo repuesto.
3. Una zona = un solo dueño (un modelo o un bloque).
4. Respetar la estructura existente y la luz horneada; lo estructural no se mueve sin confirmación.
5. QA desde cada acceso de la zona y desde arriba; captura ≥1400 px; veredicto en el formato acordado.
6. Las decisiones ya tomadas por Cristian se leen de la memoria y de la bitácora; no se vuelven a preguntar.
7. Editores y planos HTML: solo locales.

## Lecciones v104–v120 (2026-12-10 → 2026-12-15)
| Error | Causa | Regla |
|---|---|---|
| v104 borró piezas que se muestran después (pallet en horquillas, marcadores, árboles) | traté `visible=false` como basura | borrar solo lo que tiene material invisible (INV); lo oculto puede volver a mostrarse |
| Auditoría: «636 materiales redundantes» | conté sin comparar programa + uniforms | medir con firma completa: eran 20 fusionables |
| Propuse unir geometría que ya se unía | conté mallas antes de los 50 s de lote89 | medir después de que terminen los lotes |
| «La escena cambia con la velocidad de internet» | supuesto sin medir | comparar el grafo de escena de ambos caminos de carga |
| El reflejo del piso se perdía con la luz horneada | clonaba `userData.matRT` (material original sin mejoras) | clonar el material vigente en escena |
| Tonos distintos de vigas/cielo entre zonas (v115–v119) | cada zona horneada aparte con su luz y exposición, piezas cortadas en el borde | hornear todo el local en una pasada con la misma exposición, o no hornear |
| Dos pruebas sin pantalla en paralelo se cayeron | memoria | correr de a una |
- Aciertos: A/B de FPS en la misma sesión alternando corridas; KTX2 con prueba PSNR/SSIM por textura; transcodificador como archivo propio del artefacto (el CDN está bloqueado en el visor).
