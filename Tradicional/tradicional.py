def ingresar_temperaturas():
    """Función para ingresar temperaturas diarias"""
    temperaturas = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    
    for dia in dias:
        temp = float(input(f"Temperatura del {dia} (°C): "))
        temperaturas.append(temp)
    
    return temperaturas

def calcular_promedio(temps):
    """Función para calcular el promedio semanal"""
    return sum(temps) / len(temps)

def main_tradicional():
    """Función principal"""
    print("=== PROGRAMACIÓN TRADICIONAL ===")
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    print(f"\nPromedio semanal: {promedio:.2f}°C")

# Ejecutar
main_tradicional()

