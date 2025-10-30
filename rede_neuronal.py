"""
🤖 SISTEMA DE RED NEURONAL - PREDICCIÓN DE PRECIOS
===================================================
Busca autos y casas dentro de tu presupuesto usando Inteligencia Artificial

INSTRUCCIONES:
1. Ejecuta esta celda completa
2. Usa el menú interactivo que aparecerá
3. Importa datos o agrégalos manualmente
4. ¡Busca por tu presupuesto!

Creado para Google Colab
"""

# ============================================================
# INSTALACIÓN DE DEPENDENCIAS
# ============================================================
import sys
print("📦 Instalando dependencias...")
!pip install -q numpy pandas scikit-learn openpyxl matplotlib

print("✅ Dependencias instaladas\n")

# ============================================================
# IMPORTACIONES
# ============================================================
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# CLASE PRINCIPAL DEL SISTEMA
# ============================================================
class SistemaPrediccionPrecios:
    def __init__(self):
        self.modelo_autos = None
        self.modelo_casas = None
        self.scaler_autos = StandardScaler()
        self.scaler_casas = StandardScaler()
        self.datos_autos_originales = None
        self.datos_casas_originales = None
        
    def cargar_datos_autos_desde_archivo(self, archivo):
        """Cargar datos de autos desde archivo Excel o CSV"""
        try:
            if archivo.endswith('.xlsx') or archivo.endswith('.xls'):
                datos = pd.read_excel(archivo)
                print(f"✅ Archivo Excel cargado: {archivo}")
            elif archivo.endswith('.csv'):
                datos = pd.read_csv(archivo)
                print(f"✅ Archivo CSV cargado: {archivo}")
            else:
                print("❌ Error: Use .xlsx, .xls o .csv")
                return None
            
            columnas_requeridas = ['marca', 'año', 'kilometraje', 'cilindrada', 'precio']
            columnas_faltantes = [col for col in columnas_requeridas if col not in datos.columns]
            
            if columnas_faltantes:
                print(f"❌ Faltan columnas: {', '.join(columnas_faltantes)}")
                return None
            
            self.datos_autos_originales = datos
            print(f"📊 {len(datos)} autos cargados")
            return datos
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return None
    
    def cargar_datos_casas_desde_archivo(self, archivo):
        """Cargar datos de casas desde archivo Excel o CSV"""
        try:
            if archivo.endswith('.xlsx') or archivo.endswith('.xls'):
                datos = pd.read_excel(archivo)
                print(f"✅ Archivo Excel cargado: {archivo}")
            elif archivo.endswith('.csv'):
                datos = pd.read_csv(archivo)
                print(f"✅ Archivo CSV cargado: {archivo}")
            else:
                print("❌ Error: Use .xlsx, .xls o .csv")
                return None
            
            columnas_requeridas = ['ubicacion', 'metros2', 'habitaciones', 'baños', 'precio']
            columnas_faltantes = [col for col in columnas_requeridas if col not in datos.columns]
            
            if columnas_faltantes:
                print(f"❌ Faltan columnas: {', '.join(columnas_faltantes)}")
                return None
            
            self.datos_casas_originales = datos
            print(f"📊 {len(datos)} casas cargadas")
            return datos
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return None
    
    def agregar_auto_manual(self, marca, año, kilometraje, cilindrada, precio):
        """Agregar un auto manualmente"""
        nuevo_auto = pd.DataFrame({
            'marca': [marca],
            'año': [año],
            'kilometraje': [kilometraje],
            'cilindrada': [cilindrada],
            'precio': [precio]
        })
        
        if self.datos_autos_originales is None:
            self.datos_autos_originales = nuevo_auto
        else:
            self.datos_autos_originales = pd.concat([self.datos_autos_originales, nuevo_auto], ignore_index=True)
        
        print(f"✅ Auto agregado: {marca} ({año}) - ${precio:,.2f}")
        return True
    
    def agregar_casa_manual(self, ubicacion, metros2, habitaciones, baños, precio):
        """Agregar una casa manualmente"""
        nueva_casa = pd.DataFrame({
            'ubicacion': [ubicacion],
            'metros2': [metros2],
            'habitaciones': [habitaciones],
            'baños': [baños],
            'precio': [precio]
        })
        
        if self.datos_casas_originales is None:
            self.datos_casas_originales = nueva_casa
        else:
            self.datos_casas_originales = pd.concat([self.datos_casas_originales, nueva_casa], ignore_index=True)
        
        print(f"✅ Casa agregada: {ubicacion} ({metros2}m²) - ${precio:,.2f}")
        return True
    
    def entrenar_modelo_autos(self, datos_autos=None):
        """Entrenar red neuronal para autos"""
        if datos_autos is not None:
            self.datos_autos_originales = datos_autos
        
        if self.datos_autos_originales is None or len(self.datos_autos_originales) == 0:
            print("❌ Error: No hay datos de autos")
            return False
        
        print("🚗 Entrenando modelo de autos...")
        
        X = self.datos_autos_originales[['año', 'kilometraje', 'cilindrada']].values
        y = self.datos_autos_originales['precio'].values
        
        X_scaled = self.scaler_autos.fit_transform(X)
        
        if len(X_scaled) > 4:
            X_train, X_test, y_train, y_test = train_test_split(
                X_scaled, y, test_size=0.2, random_state=42
            )
        else:
            X_train, y_train = X_scaled, y
            X_test, y_test = X_scaled, y
        
        self.modelo_autos = MLPRegressor(
            hidden_layer_sizes=(100, 50, 25),
            activation='relu',
            solver='adam',
            max_iter=2000,
            random_state=42
        )
        
        self.modelo_autos.fit(X_train, y_train)
        score = self.modelo_autos.score(X_test, y_test)
        
        print(f"✅ Modelo entrenado con {len(self.datos_autos_originales)} autos")
        print(f"📊 Precisión: {score:.2%}")
        return True
        
    def entrenar_modelo_casas(self, datos_casas=None):
        """Entrenar red neuronal para casas"""
        if datos_casas is not None:
            self.datos_casas_originales = datos_casas
        
        if self.datos_casas_originales is None or len(self.datos_casas_originales) == 0:
            print("❌ Error: No hay datos de casas")
            return False
        
        print("🏠 Entrenando modelo de casas...")
        
        X = self.datos_casas_originales[['metros2', 'habitaciones', 'baños']].values
        y = self.datos_casas_originales['precio'].values
        
        X_scaled = self.scaler_casas.fit_transform(X)
        
        if len(X_scaled) > 4:
            X_train, X_test, y_train, y_test = train_test_split(
                X_scaled, y, test_size=0.2, random_state=42
            )
        else:
            X_train, y_train = X_scaled, y
            X_test, y_test = X_scaled, y
        
        self.modelo_casas = MLPRegressor(
            hidden_layer_sizes=(100, 50, 25),
            activation='relu',
            solver='adam',
            max_iter=2000,
            random_state=42
        )
        
        self.modelo_casas.fit(X_train, y_train)
        score = self.modelo_casas.score(X_test, y_test)
        
        print(f"✅ Modelo entrenado con {len(self.datos_casas_originales)} casas")
        print(f"📊 Precisión: {score:.2%}")
        return True
        
    def buscar_autos_por_presupuesto(self, presupuesto):
        """Buscar autos dentro del presupuesto"""
        if self.datos_autos_originales is None or len(self.datos_autos_originales) == 0:
            print("❌ No hay datos de autos")
            return None
            
        print(f"\n💰 Buscando autos con presupuesto: ${presupuesto:,.2f}")
        print("-" * 60)
        
        autos_disponibles = []
        
        for idx, row in self.datos_autos_originales.iterrows():
            if row['precio'] <= presupuesto:
                autos_disponibles.append({
                    'marca': row['marca'],
                    'año': int(row['año']),
                    'kilometraje': int(row['kilometraje']),
                    'cilindrada': row['cilindrada'],
                    'precio': row['precio'],
                    'restante': presupuesto - row['precio']
                })
        
        autos_disponibles.sort(key=lambda x: x['precio'], reverse=True)
        
        if autos_disponibles:
            print(f"🎉 Encontré {len(autos_disponibles)} autos:\n")
            for i, auto in enumerate(autos_disponibles, 1):
                print(f"{i}. {auto['marca']} ({auto['año']})")
                print(f"   Precio: ${auto['precio']:,.2f}")
                print(f"   Kilometraje: {auto['kilometraje']:,} km")
                print(f"   Cilindrada: {auto['cilindrada']}L")
                print(f"   Te sobran: ${auto['restante']:,.2f}\n")
        else:
            print("😞 No hay autos con ese presupuesto")
            
        return autos_disponibles
    
    def buscar_casas_por_presupuesto(self, presupuesto):
        """Buscar casas dentro del presupuesto"""
        if self.datos_casas_originales is None or len(self.datos_casas_originales) == 0:
            print("❌ No hay datos de casas")
            return None
            
        print(f"\n💰 Buscando casas con presupuesto: ${presupuesto:,.2f}")
        print("-" * 60)
        
        casas_disponibles = []
        
        for idx, row in self.datos_casas_originales.iterrows():
            if row['precio'] <= presupuesto:
                casas_disponibles.append({
                    'ubicacion': row['ubicacion'],
                    'metros2': int(row['metros2']),
                    'habitaciones': int(row['habitaciones']),
                    'baños': int(row['baños']),
                    'precio': row['precio'],
                    'restante': presupuesto - row['precio']
                })
        
        casas_disponibles.sort(key=lambda x: x['precio'], reverse=True)
        
        if casas_disponibles:
            print(f"🎉 Encontré {len(casas_disponibles)} casas:\n")
            for i, casa in enumerate(casas_disponibles, 1):
                print(f"{i}. Casa en {casa['ubicacion']}")
                print(f"   Precio: ${casa['precio']:,.2f}")
                print(f"   Tamaño: {casa['metros2']} m²")
                print(f"   Habitaciones: {casa['habitaciones']}")
                print(f"   Baños: {casa['baños']}")
                print(f"   Te sobran: ${casa['restante']:,.2f}\n")
        else:
            print("😞 No hay casas con ese presupuesto")
            
        return casas_disponibles
    
    def mostrar_resumen_autos(self):
        """Mostrar resumen de autos"""
        if self.datos_autos_originales is None or len(self.datos_autos_originales) == 0:
            print("❌ No hay datos de autos")
            return
        
        print("\n" + "=" * 60)
        print("📊 RESUMEN DE AUTOS")
        print("=" * 60)
        print(f"Total: {len(self.datos_autos_originales)}")
        print(f"Precio mínimo: ${self.datos_autos_originales['precio'].min():,.2f}")
        print(f"Precio máximo: ${self.datos_autos_originales['precio'].max():,.2f}")
        print(f"Precio promedio: ${self.datos_autos_originales['precio'].mean():,.2f}")
        print("=" * 60)
    
    def mostrar_resumen_casas(self):
        """Mostrar resumen de casas"""
        if self.datos_casas_originales is None or len(self.datos_casas_originales) == 0:
            print("❌ No hay datos de casas")
            return
        
        print("\n" + "=" * 60)
        print("📊 RESUMEN DE CASAS")
        print("=" * 60)
        print(f"Total: {len(self.datos_casas_originales)}")
        print(f"Precio mínimo: ${self.datos_casas_originales['precio'].min():,.2f}")
        print(f"Precio máximo: ${self.datos_casas_originales['precio'].max():,.2f}")
        print(f"Precio promedio: ${self.datos_casas_originales['precio'].mean():,.2f}")
        print("=" * 60)

# ============================================================
# CREAR DATOS DE EJEMPLO
# ============================================================
def crear_datos_ejemplo():
    """Crear datos de ejemplo para demostración"""
    
    # Datos de ejemplo para AUTOS
    datos_autos_ejemplo = pd.DataFrame({
        'marca': [
            'Toyota Corolla', 'Honda Civic', 'Ford Focus', 'Chevrolet Aveo',
            'Nissan Sentra', 'Mazda 3', 'Hyundai Elantra', 'Volkswagen Jetta',
            'Kia Rio', 'Suzuki Swift', 'Renault Logan', 'Peugeot 208',
            'Toyota Yaris', 'Honda Fit', 'Chevrolet Spark', 'Nissan Versa',
            'Mazda 2', 'Ford Fiesta', 'Hyundai Accent', 'Volkswagen Polo'
        ],
        'año': [
            2018, 2019, 2017, 2016, 2020, 2018, 2019, 2017,
            2015, 2016, 2018, 2019, 2020, 2017, 2015, 2018,
            2021, 2019, 2018, 2020
        ],
        'kilometraje': [
            45000, 35000, 60000, 75000, 25000, 40000, 30000, 65000,
            85000, 70000, 50000, 28000, 20000, 55000, 90000, 48000,
            15000, 32000, 42000, 22000
        ],
        'cilindrada': [
            1.8, 2.0, 1.6, 1.4, 1.8, 2.0, 1.6, 1.4,
            1.2, 1.4, 1.6, 1.2, 1.5, 1.5, 1.0, 1.6,
            1.5, 1.6, 1.4, 1.6
        ],
        'precio': [
            8500, 12000, 6500, 4500, 14000, 9500, 11000, 7000,
            3500, 4800, 7500, 9000, 13500, 6200, 3000, 7800,
            15000, 10500, 8800, 14500
        ]
    })
    
    # Datos de ejemplo para CASAS
    datos_casas_ejemplo = pd.DataFrame({
        'ubicacion': [
            'Centro', 'Norte', 'Sur', 'Este', 'Oeste', 'Suburbio',
            'Centro', 'Norte', 'Sur', 'Este', 'Oeste', 'Suburbio',
            'Centro', 'Norte', 'Sur', 'Este', 'Oeste', 'Suburbio',
            'Centro', 'Norte'
        ],
        'metros2': [
            80, 120, 95, 150, 110, 200, 65, 140, 85, 180,
            100, 220, 75, 130, 90, 160, 105, 190, 70, 125
        ],
        'habitaciones': [
            2, 3, 2, 4, 3, 5, 1, 3, 2, 4,
            3, 5, 2, 3, 2, 4, 3, 4, 2, 3
        ],
        'baños': [
            1, 2, 1, 2, 2, 3, 1, 2, 1, 3,
            2, 3, 1, 2, 1, 2, 2, 3, 1, 2
        ],
        'precio': [
            45000, 85000, 55000, 120000, 75000, 180000, 35000, 95000,
            48000, 145000, 68000, 195000, 42000, 88000, 52000, 125000,
            72000, 165000, 38000, 90000
        ]
    })
    
    return datos_autos_ejemplo, datos_casas_ejemplo

# ============================================================
# MENÚ INTERACTIVO PARA GOOGLE COLAB
# ============================================================
def menu_google_colab():
    """Menú interactivo optimizado para Google Colab"""
    
    print("\n" + "=" * 70)
    print("🤖 SISTEMA DE RED NEURONAL - PREDICCIÓN DE PRECIOS")
    print("=" * 70)
    print("\n💡 Usa datos de ejemplo o agrega los tuyos\n")
    
    # Crear sistema
    sistema = SistemaPrediccionPrecios()
    
    # Preguntar si quiere usar datos de ejemplo
    print("¿Deseas cargar datos de ejemplo para probar el sistema?")
    print("1. Sí, usar datos de ejemplo (20 autos y 20 casas)")
    print("2. No, agregaré mis propios datos")
    
    opcion = input("\n👉 Opción (1 o 2): ").strip()
    
    if opcion == '1':
        print("\n📊 Cargando datos de ejemplo...")
        datos_autos, datos_casas = crear_datos_ejemplo()
        sistema.datos_autos_originales = datos_autos
        sistema.datos_casas_originales = datos_casas
        print(f"✅ {len(datos_autos)} autos y {len(datos_casas)} casas cargados")
        
        # Entrenar automáticamente
        print("\n🧠 Entrenando modelos...")
        sistema.entrenar_modelo_autos()
        sistema.entrenar_modelo_casas()
    else:
        print("\n✍️ Modo manual activado")
    
    # Menú principal
    while True:
        print("\n" + "=" * 70)
        print("📋 MENÚ PRINCIPAL")
        print("=" * 70)
        print("1. ✍️  Agregar auto manualmente")
        print("2. ✍️  Agregar casa manualmente")
        print("3. 🧠 Entrenar modelos")
        print("4. 💰 Buscar por presupuesto")
        print("5. 📊 Ver resumen de datos")
        print("6. 📂 Ver todos los datos")
        print("7. ❌ Salir")
        print("=" * 70)
        
        opcion = input("\n👉 Selecciona una opción: ").strip()
        
        if opcion == '1':
            # Agregar auto
            print("\n🚗 AGREGAR AUTO")
            print("-" * 70)
            try:
                marca = input("Marca y modelo: ")
                año = int(input("Año: "))
                km = int(input("Kilometraje: "))
                cil = float(input("Cilindrada (L): "))
                precio = float(input("Precio ($): "))
                sistema.agregar_auto_manual(marca, año, km, cil, precio)
                
                if input("\n¿Agregar otro? (s/n): ").lower() == 's':
                    continue
            except ValueError:
                print("❌ Error: Valores inválidos")
        
        elif opcion == '2':
            # Agregar casa
            print("\n🏠 AGREGAR CASA")
            print("-" * 70)
            try:
                ubicacion = input("Ubicación: ")
                m2 = int(input("Metros cuadrados: "))
                hab = int(input("Habitaciones: "))
                ban = int(input("Baños: "))
                precio = float(input("Precio ($): "))
                sistema.agregar_casa_manual(ubicacion, m2, hab, ban, precio)
                
                if input("\n¿Agregar otra? (s/n): ").lower() == 's':
                    continue
            except ValueError:
                print("❌ Error: Valores inválidos")
        
        elif opcion == '3':
            # Entrenar modelos
            print("\n🧠 ENTRENAR MODELOS")
            print("-" * 70)
            print("1. Entrenar modelo de autos")
            print("2. Entrenar modelo de casas")
            print("3. Entrenar ambos")
            
            sub_opcion = input("\n👉 Opción: ").strip()
            
            if sub_opcion == '1':
                sistema.entrenar_modelo_autos()
            elif sub_opcion == '2':
                sistema.entrenar_modelo_casas()
            elif sub_opcion == '3':
                sistema.entrenar_modelo_autos()
                sistema.entrenar_modelo_casas()
        
        elif opcion == '4':
            # Buscar por presupuesto
            print("\n💰 BUSCAR POR PRESUPUESTO")
            print("-" * 70)
            try:
                presupuesto = float(input("Ingresa tu presupuesto ($): "))
                
                print("\n¿Qué deseas buscar?")
                print("1. Autos")
                print("2. Casas")
                print("3. Ambos")
                
                sub_opcion = input("\n👉 Opción: ").strip()
                
                if sub_opcion == '1':
                    sistema.buscar_autos_por_presupuesto(presupuesto)
                elif sub_opcion == '2':
                    sistema.buscar_casas_por_presupuesto(presupuesto)
                elif sub_opcion == '3':
                    sistema.buscar_autos_por_presupuesto(presupuesto)
                    sistema.buscar_casas_por_presupuesto(presupuesto)
            except ValueError:
                print("❌ Error: Presupuesto inválido")
        
        elif opcion == '5':
            # Ver resumen
            print("\n📊 VER RESUMEN")
            print("-" * 70)
            sistema.mostrar_resumen_autos()
            sistema.mostrar_resumen_casas()
        
        elif opcion == '6':
            # Ver todos los datos
            print("\n📂 TODOS LOS DATOS")
            print("-" * 70)
            if sistema.datos_autos_originales is not None:
                print("\n🚗 AUTOS:")
                print(sistema.datos_autos_originales.to_string())
            else:
                print("\n🚗 No hay datos de autos")
            
            if sistema.datos_casas_originales is not None:
                print("\n🏠 CASAS:")
                print(sistema.datos_casas_originales.to_string())
            else:
                print("\n🏠 No hay datos de casas")
        
        elif opcion == '7':
            # Salir
            print("\n" + "=" * 70)
            print("👋 ¡Gracias por usar el sistema!")
            print("=" * 70)
            break
        
        else:
            print("❌ Opción inválida")
        
        input("\n⏸️  Presiona Enter para continuar...")

# ============================================================
# EJECUTAR EL SISTEMA
# ============================================================
print("\n" + "=" * 70)
print("✅ SISTEMA CARGADO CORRECTAMENTE")
print("=" * 70)
print("\n🎯 El sistema está listo para usar")
print("\n💡 Para iniciar, ejecuta: menu_google_colab()")
print("\nO copia y ejecuta este código:")
print("\n" + "─" * 70)
print("menu_google_colab()")
print("─" * 70)

# Iniciar automáticamente (descomenta la siguiente línea si quieres que inicie solo)
menu_google_colab()
