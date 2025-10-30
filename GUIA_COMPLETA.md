# 🚀 GUÍA COMPLETA DEL SISTEMA DE PREDICCIÓN DE PRECIOS

## 📋 Contenido del Sistema

Este sistema incluye:

1. **sistema_prediccion_mejorado.py** - Motor principal con la red neuronal
2. **menu_interactivo.py** - Menú interactivo fácil de usar
3. **crear_plantillas.py** - Genera plantillas de ejemplo
4. **plantilla_autos.xlsx/csv** - Plantilla de ejemplo para autos
5. **plantilla_casas.xlsx/csv** - Plantilla de ejemplo para casas

---

## 🎯 TRES FORMAS DE USAR EL SISTEMA

### 📌 Opción 1: Usar el Menú Interactivo (MÁS FÁCIL)

```bash
python menu_interactivo.py
```

El menú te guiará paso a paso:
- Importar archivos
- Agregar datos manualmente
- Buscar por presupuesto
- Y mucho más...

### 📌 Opción 2: Importar desde Excel o CSV

1. **Edita las plantillas** (plantilla_autos.xlsx o plantilla_casas.xlsx)
2. **Agrega tus datos** siguiendo el formato
3. **Usa el menú interactivo** para importarlos

### 📌 Opción 3: Programar tu propio script

```python
from sistema_prediccion_mejorado import SistemaPrediccionPrecios

sistema = SistemaPrediccionPrecios()

# Importar desde archivo
datos_autos = sistema.cargar_datos_autos_desde_archivo('mis_autos.xlsx')
sistema.entrenar_modelo_autos(datos_autos)

# Buscar por presupuesto
sistema.buscar_autos_por_presupuesto(5000)
```

---

## 📂 FORMATO DE ARCHIVOS

### Para AUTOS (Excel o CSV):

| marca          | año  | kilometraje | cilindrada | precio |
|----------------|------|-------------|------------|--------|
| Toyota Corolla | 2018 | 45000       | 1.8        | 8500   |
| Honda Civic    | 2019 | 35000       | 2.0        | 12000  |

**Columnas requeridas:**
- `marca` - Nombre del auto (texto)
- `año` - Año de fabricación (número)
- `kilometraje` - Kilómetros recorridos (número)
- `cilindrada` - Cilindrada en litros (número decimal)
- `precio` - Precio en dólares (número)

### Para CASAS (Excel o CSV):

| ubicacion | metros2 | habitaciones | baños | precio |
|-----------|---------|--------------|-------|--------|
| Centro    | 80      | 2            | 1     | 45000  |
| Norte     | 120     | 3            | 2     | 85000  |

**Columnas requeridas:**
- `ubicacion` - Ubicación de la casa (texto)
- `metros2` - Metros cuadrados (número)
- `habitaciones` - Número de habitaciones (número)
- `baños` - Número de baños (número)
- `precio` - Precio en dólares (número)

---

## 🎮 GUÍA DEL MENÚ INTERACTIVO

### 1️⃣ Importar datos desde archivo

```
1. Selecciona la opción 1 o 2 del menú
2. Ingresa la ruta del archivo (ej: plantilla_autos.xlsx)
3. El sistema cargará los datos automáticamente
```

**Ejemplo:**
```
Ingresa la ruta del archivo: plantilla_autos.xlsx
✅ Archivo Excel cargado: plantilla_autos.xlsx
📊 Se cargaron 10 autos
```

### 2️⃣ Agregar datos manualmente

```
1. Selecciona la opción 3 (autos) o 4 (casas)
2. Sigue las instrucciones en pantalla
3. Puedes agregar múltiples registros
```

**Ejemplo para Auto:**
```
Marca y modelo del auto: Toyota Camry
Año de fabricación: 2020
Kilometraje (km): 30000
Cilindrada (litros): 2.5
Precio ($): 15000
✅ Auto agregado: Toyota Camry (2020) - $15,000.00
```

### 3️⃣ Entrenar los modelos

```
1. Asegúrate de tener datos cargados
2. Selecciona la opción 5
3. Elige qué modelo entrenar (autos, casas o ambos)
```

**Salida esperada:**
```
🚗 Entrenando modelo de autos...
✅ Modelo de autos entrenado con 10 ejemplos
📊 Precisión: 85.47%
```

### 4️⃣ Buscar por presupuesto

```
1. Selecciona la opción 6
2. Ingresa tu presupuesto en dólares
3. Elige qué buscar (autos, casas o ambos)
```

**Ejemplo:**
```
Ingresa tu presupuesto ($): 5000

💰 Buscando autos con presupuesto: $5,000.00
------------------------------------------------------------
🎉 Encontré 3 autos dentro de tu presupuesto:

1. Suzuki Swift (2016)
   Precio: $4,800.00
   Kilometraje: 70,000 km
   Cilindrada: 1.4L
   Te sobrarían: $200.00
```

---

## 💻 USO PROGRAMÁTICO (AVANZADO)

### Ejemplo Completo:

```python
from sistema_prediccion_mejorado import SistemaPrediccionPrecios
import pandas as pd

# Crear sistema
sistema = SistemaPrediccionPrecios()

# ===== MÉTODO 1: Cargar desde archivo =====
datos_autos = sistema.cargar_datos_autos_desde_archivo('plantilla_autos.xlsx')
datos_casas = sistema.cargar_datos_casas_desde_archivo('plantilla_casas.csv')

# ===== MÉTODO 2: Agregar manualmente =====
sistema.agregar_auto_manual(
    marca='Toyota Yaris',
    año=2021,
    kilometraje=15000,
    cilindrada=1.5,
    precio=13500
)

sistema.agregar_casa_manual(
    ubicacion='Centro',
    metros2=95,
    habitaciones=2,
    baños=2,
    precio=65000
)

# ===== MÉTODO 3: Crear DataFrame directamente =====
mis_autos = pd.DataFrame({
    'marca': ['Ford Fiesta', 'Chevrolet Spark'],
    'año': [2018, 2017],
    'kilometraje': [40000, 55000],
    'cilindrada': [1.6, 1.2],
    'precio': [7500, 5200]
})

# Entrenar modelos
sistema.entrenar_modelo_autos(datos_autos)  # O usar mis_autos
sistema.entrenar_modelo_casas(datos_casas)

# Buscar por presupuesto
presupuesto = 10000
autos = sistema.buscar_autos_por_presupuesto(presupuesto)
casas = sistema.buscar_casas_por_presupuesto(presupuesto)

# Ver resúmenes
sistema.mostrar_resumen_autos()
sistema.mostrar_resumen_casas()

# Exportar datos
sistema.exportar_datos_autos('mis_autos_actualizados.xlsx')
sistema.exportar_datos_casas('mis_casas_actualizadas.xlsx')
```

---

## 📊 FUNCIONES DISPONIBLES

### Carga de Datos:
- `cargar_datos_autos_desde_archivo(archivo)` - Cargar autos desde Excel/CSV
- `cargar_datos_casas_desde_archivo(archivo)` - Cargar casas desde Excel/CSV
- `agregar_auto_manual(marca, año, km, cilindrada, precio)` - Agregar auto
- `agregar_casa_manual(ubicacion, m2, hab, baños, precio)` - Agregar casa

### Entrenamiento:
- `entrenar_modelo_autos(datos)` - Entrenar red neuronal de autos
- `entrenar_modelo_casas(datos)` - Entrenar red neuronal de casas

### Búsqueda:
- `buscar_autos_por_presupuesto(presupuesto)` - Buscar autos
- `buscar_casas_por_presupuesto(presupuesto)` - Buscar casas

### Análisis:
- `mostrar_resumen_autos()` - Ver estadísticas de autos
- `mostrar_resumen_casas()` - Ver estadísticas de casas

### Exportación:
- `exportar_datos_autos(archivo)` - Exportar autos a Excel
- `exportar_datos_casas(archivo)` - Exportar casas a Excel

---

## 📝 PREPARAR TUS DATOS EN EXCEL

### Paso a Paso:

1. **Abre** `plantilla_autos.xlsx` o `plantilla_casas.xlsx`
2. **Borra** los datos de ejemplo (o déjalos para practicar)
3. **Agrega** tus datos fila por fila
4. **Guarda** el archivo
5. **Importa** usando el menú interactivo

### Consejos:
- ✅ Usa al menos 10 registros para mejores predicciones
- ✅ Mantén los nombres de las columnas exactos
- ✅ No dejes celdas vacías
- ✅ Usa números sin símbolos (5000 en vez de $5,000)
- ✅ Para decimales usa punto (1.6 en vez de 1,6)

---

## 🎯 CASOS DE USO

### Caso 1: Encontrar el mejor auto para mi presupuesto
```python
sistema = SistemaPrediccionPrecios()
sistema.cargar_datos_autos_desde_archivo('mercado_autos.xlsx')
sistema.entrenar_modelo_autos()
sistema.buscar_autos_por_presupuesto(8000)
```

### Caso 2: Comparar opciones de casas
```python
sistema = SistemaPrediccionPrecios()
sistema.cargar_datos_casas_desde_archivo('casas_disponibles.xlsx')
sistema.entrenar_modelo_casas()
sistema.buscar_casas_por_presupuesto(100000)
sistema.mostrar_resumen_casas()
```

### Caso 3: Agregar datos progresivamente
```python
sistema = SistemaPrediccionPrecios()

# Semana 1: Agrego algunos autos
sistema.agregar_auto_manual('Toyota', 2019, 35000, 1.8, 11000)
sistema.agregar_auto_manual('Honda', 2020, 25000, 2.0, 13000)

# Semana 2: Agrego más autos
sistema.cargar_datos_autos_desde_archivo('mas_autos.xlsx')

# Entrenar con todos los datos
sistema.entrenar_modelo_autos()

# Exportar para respaldo
sistema.exportar_datos_autos('todos_mis_autos.xlsx')
```

---

## ⚠️ SOLUCIÓN DE PROBLEMAS

### "❌ Error: Faltan las columnas..."
**Solución:** Verifica que tu archivo tenga EXACTAMENTE estos nombres de columna:
- Autos: `marca`, `año`, `kilometraje`, `cilindrada`, `precio`
- Casas: `ubicacion`, `metros2`, `habitaciones`, `baños`, `precio`

### "❌ Error: El archivo no existe"
**Solución:** 
- Verifica la ruta del archivo
- Usa rutas completas: `/home/usuario/datos/mis_autos.xlsx`
- O coloca el archivo en la misma carpeta del script

### "Precisión muy baja (<40%)"
**Solución:**
- Agrega más datos (mínimo 15-20 registros)
- Verifica que los datos sean consistentes
- Asegúrate de que los precios sean realistas

### "No hay datos para entrenar"
**Solución:**
- Primero importa o agrega datos (opciones 1-4)
- Luego entrena los modelos (opción 5)

---

## 🌟 TIPS Y MEJORES PRÁCTICAS

1. **Más datos = Mejores predicciones**
   - Mínimo recomendado: 15 registros
   - Ideal: 50+ registros

2. **Datos de calidad**
   - Usa precios reales de tu mercado local
   - Actualiza los datos regularmente
   - Elimina datos inconsistentes

3. **Organización**
   - Crea diferentes archivos por categoría
   - Usa nombres descriptivos (autos_usados_2024.xlsx)
   - Mantén respaldos de tus datos

4. **Flujo de trabajo recomendado**
   ```
   Importar datos → Entrenar modelo → Buscar por presupuesto
   ```

5. **Actualización continua**
   - Agrega nuevas opciones que encuentres
   - Actualiza precios si cambian
   - Re-entrena el modelo periódicamente

---

## 📞 COMANDOS RÁPIDOS

```bash
# Instalar dependencias
pip install numpy pandas scikit-learn openpyxl --break-system-packages

# Crear plantillas de ejemplo
python crear_plantillas.py

# Iniciar menú interactivo
python menu_interactivo.py

# Ejecutar script personalizado
python tu_script.py
```

---

## 🎓 ENTENDIENDO LA RED NEURONAL

**¿Cómo aprende?**
1. Lee tus datos (características + precios)
2. Encuentra patrones entre las características y los precios
3. Aprende a predecir precios basándose en esos patrones

**Precisión:**
- 90-100%: Excelente
- 70-90%: Bueno
- 50-70%: Aceptable (necesitas más datos)
- <50%: Malo (agrega más datos o revisa inconsistencias)

**¿Por qué fallan las predicciones?**
- Pocos datos de entrenamiento
- Datos inconsistentes o erróneos
- Mercado muy variable
- Factores externos no considerados

---

## ✅ CHECKLIST DE INICIO RÁPIDO

- [ ] Instalar dependencias
- [ ] Ejecutar `crear_plantillas.py`
- [ ] Editar plantillas con tus datos
- [ ] Ejecutar `menu_interactivo.py`
- [ ] Importar datos (opción 1 o 2)
- [ ] Entrenar modelos (opción 5)
- [ ] Buscar por presupuesto (opción 6)
- [ ] ¡Disfrutar del sistema! 🎉

---

**¡Listo para empezar! 🚀**

Si tienes dudas, revisa los ejemplos en esta guía o explora el código fuente.
