# Herramientas de QA de la copia de trabajo (sesión 2026-12-10)

Corren en un contenedor Linux con Python 3 + Playwright + Google Chrome (SwiftShader). Sirven la carpeta del artefacto con un servidor local.

- harness.py: abre la página sin pantalla y espera a que carguen sala, edificio, kit, calles y luces.
- run_inv2.py + inventory2.js: inventario de toda la escena (visible, oculto, aplastado, instancias en 0) con clave estable padre/nombre|vértices|centro.
- toggle3.py: prueba todos los botones/vistas y registra qué objetos llegan a verse alguna vez.
- qa.py: 8 vistas fijas a 1440×900 + llamadas de dibujo; para comparar dos carpetas.
- purga105.js / retiros106.js: bloques insertados en index.html (v105 y v106). purga_keys105.json = firmas usadas.
- versionar.py: pone ?v=<huella> a cada archivo de datos (correr antes de publicar).
- unifica.js: mide materiales fusionables (por programa de sombreado y uniformes reales).
- n2check.py: verifica que el 2º nivel arme la bandeja del tablero.
- l89.py: mide la unión de geometría v89 (lote89) en el tiempo.
- shots.py: capturas de cerca con y sin una pieza.
Regla: medir ms solo en el PC de Cristian (SwiftShader no sirve para comparar tiempos).
