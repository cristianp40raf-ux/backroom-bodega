# Pendientes del proyecto (recordatorio)

Actualizado: 2026-11-29 · Última versión publicada: v95

## Reglas vigentes
- Modelo en Blender; no bajar calidad de texturas (excepción: personas).
- Sin marcas reales (PRIME sí se puede); personas solo como IDs.
- **FPS: base 30; más es mejor** (antes: objetivo 60, mínimo 35).
- **Carpeta "texturas" permitida**: revisar y usar lo que sirva. ProyectG sigue sin usarse.
- Lo no verificado = SUPUESTO; respaldo antes de editar; no tocar lógica interna.
- QA con capturas ≥1400 px y veredicto explícito.
- No subir fotos del local al repo público sin permiso.

## Etapas que faltan
- [~] 6. Luz horneada: piso de la trastienda con luz física de los 49 tubos (v94). Bodega agregada en v95. Falta: muros y sala
- [x] 3. Niebla y horizonte (v94: el exterior se funde con la noche en el borde)
- [x] 4. Pantalla de carga hasta que lleguen sala, edificio, kit, calles y luces (v94)
- [~] 7. Modo "Marco" (v94, botón Marco) — confirmar si el diseño es el que imaginaba Cristian
- [x] 8. Evaluación WebGPU y app (docs/EVALUACION_WEBGPU_APP.md): no migrar; PWA si se quiere app

## Pendientes abiertos
- [ ] Patio: corregir los cambios que aparecieron (posible origen: agrupación v89 o capa de sombra v93 — SUPUESTO)
- [ ] Muros duplicados de la bodega base (9–13 cm delante del edificio): ¿quitar caras sur y este?
- [ ] Confirmar si la rampa de riel junto al reciclador es real
- [ ] Ocultar el contenido de la sala cuando se está en la bodega
- [ ] Medir FPS en el PC de Cristian (botón «Probar rendimiento» del simulador)
- [x] Lúmenes: Cristian no tiene el dato → valores estándar (1,2 m 1 800 lm; 1,5 m 2 400 lm)
- [ ] Muro de la sala visto desde la trastienda: real blanco con parches de yeso; en el sim es gris
- [ ] Planchas de aluminio en la base de los paneles de cámara
- [ ] Confirmar que kit mont_*, br_*, pl_* son fijos (SUPUESTO)
- [ ] Revisar el punto exacto del pasillo norte (sombra v93) en su pantalla

## Hecho
- v94 (index.html) piso granítico CC0, panel limpio, cielo de hormigón, reflejo físico de tubos, luz horneada del piso (trastienda), borde del barrio, pantalla de carga, modo Marco
- v88 nitidez · v89–v91 optimización modo normal y carga binaria · v90 Cine eliminado · v92–v93 sombra de contacto del piso
- [ ] ¿Existe en la realidad un tubo atravesado en la esquina donde el pasillo norte cruza el de cámaras? (su reflejo es la franja horizontal)
