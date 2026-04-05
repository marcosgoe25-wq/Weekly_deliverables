**Week2 - inventario.py**

**Qué hace el programa:**
Sistema menú que permite agregar múltiples productos, mostrar lista y calcular estadísticas totales.

**Cómo funciona paso a paso:**
1. Muestra **menú** (1.Agregar, 2.Mostrar, 3.Estadísticas, 4.Salir)
2. Si 1.Agregar: pide nombre/precio/cantidad (valida errores), guarda en **lista inventario** como diccionario
3. Si 2.Mostrar: recorre lista con for, muestra todos o "vacío" si no hay
4. Si 3.Estadísticas: cuenta productos (len), suma todos precio×cantidad con for
5. Repite menú hasta 4.Salir
6. Si opción inválida: pide de nuevo

**Ejecutar:** `python week2/inventario.py`

**Ejemplo:** Agrega 2 productos → Muestra → Stats (2 prod, total valor) → Salir
