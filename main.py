# SISTEMA INTEGRADO DE GESTIÓN - BOTICAS MIFARMA
# Archivo principal: main.py

from Inventario import moduloinventario
from Ventas import moduloventas
from Monitoreo import modulomonitoreo
from Personal import modulopersonal 

# Listas compartidas del catálogo inicial de Mifarma
codigos = ["MED-001", "MED-002", "MED-003"]
nombres = ["PARACETAMOL 500MG", "IBUPROFENO 400MG", "AMOXICILINA 500MG"]
stocks = [45, 8, 12]
stock_minimos = [20, 15, 15]

opcion = ""

while opcion != "5":
    print("\n==============================================")
    print("    SISTEMA INTEGRADO DE GESTIÓN - MIFARMA    ")
    print("==============================================")
    print("1. Módulo de Registro y Control de Inventario")
    print("2. Módulo de Ventas y Facturación")
    print("3. Módulo de Gestión de Personal")
    print("4. Módulo de Monitoreo de Servicios TI")
    print("5. Salir del sistema")
    print("==============================================")
    
    opcion = input("Seleccione una opción (1-5): ").strip()

    if opcion == "1":
        moduloinventario(codigos, nombres, stocks, stock_minimos)
    elif opcion == "2":
        moduloventas()
    elif opcion == "3":
        modulopersonal()
    elif opcion == "4":
        modulomonitoreo()
    elif opcion == "5":
        print("\nCerrando el sistema de Mifarma... ¡Hasta luego!")
    else:
        print("\nError: Opción no válida. Por favor ingrese un número del 1 al 5.")