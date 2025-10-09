# Gestión de Calorías Consumidas
# Examen práctico - Análisis de consumo calórico semanal

# Datos iniciales
personas = ["Pedro", "Carla", "Laura", "José", "Marta"]

calorias_pedro = (2000, 1800, 2100, 2000, 1900, 2500, 2200)
calorias_carla = (1500, 1600, 1700, 1550, 1500, 1800, 1900)
calorias_laura = (2500, 2600, 2400, 2300, 2400, 2500, 2600)
calorias_jose = (1800, 1900, 2000, 2100, 2000, 1900, 1800)
calorias_marta = (1300, 1400, 1350, 1250, 1200, 1500, 1600)

# 1. Relacionar cada persona con sus calorías diarias en un diccionario
calorias_por_persona = {
    "Pedro": calorias_pedro,
    "Carla": calorias_carla,
    "Laura": calorias_laura,
    "José": calorias_jose,
    "Marta": calorias_marta
}

print("=== GESTIÓN DE CALORÍAS CONSUMIDAS ===\n")

# 2. Calcular el consumo promedio semanal de calorías
print("Consumo promedio semanal:")
for nombre, calorias_diarias in calorias_por_persona.items():
    promedio_semanal = sum(calorias_diarias) / len(calorias_diarias)
    print(f"{nombre}: {promedio_semanal:.1f} calorías promedio")

print("\n" + "="*50 + "\n")

# 3. Evaluar si el promedio semanal está por encima de 2000 calorías
print("Evaluación del consumo:")
for nombre, calorias_diarias in calorias_por_persona.items():
    promedio_semanal = sum(calorias_diarias) / len(calorias_diarias)
    
    if promedio_semanal > 2000:
        print(f"{nombre} tiene consumo alto")
    else:
        print(f"{nombre} tiene consumo dentro del rango recomendado")

print("\n" + "="*50 + "\n")

# Información adicional para el examen
print("Datos detallados por persona:")
for nombre, calorias_diarias in calorias_por_persona.items():
    promedio = sum(calorias_diarias) / len(calorias_diarias)
    total_semanal = sum(calorias_diarias)
    print(f"\n{nombre}:")
    print(f"  Calorías diarias: {calorias_diarias}")
    print(f"  Total semanal: {total_semanal} calorías")
    print(f"  Promedio diario: {promedio:.1f} calorías")
