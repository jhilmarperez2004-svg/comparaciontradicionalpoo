class DiaClima:
    """Clase que representa un día con su temperatura"""
    def __init__(self, nombre_dia):
        self.nombre_dia = nombre_dia
        self.temperatura = 0
    
    def ingresar_temperatura(self):
        """Método para ingresar la temperatura del día"""
        self.temperatura = float(input(f"Temperatura del {self.nombre_dia} (°C): "))

class SemanaClima:
    """Clase que maneja la semana completa"""
    def __init__(self):
        self.dias = []
        self.crear_dias()
    
    def crear_dias(self):
        """Crea los objetos DiaClima para toda la semana"""
        dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
        for dia in dias_semana:
            self.dias.append(DiaClima(dia))
    
    def ingresar_datos(self):
        """Ingresa temperaturas para todos los días"""
        print("\n=== PROGRAMACIÓN ORIENTADA A OBJETOS ===")
        for dia in self.dias:
            dia.ingresar_temperatura()
    
    def calcular_promedio(self):
        """Calcula el promedio semanal"""
        total = sum([dia.temperatura for dia in self.dias])
        return total / len(self.dias)
    
    def mostrar_promedio(self):
        """Muestra el resultado"""
        promedio = self.calcular_promedio()
        print(f"\nPromedio semanal: {promedio:.2f}°C")

# Herencia (opcional) - Versión extendida
class SemanaClimaExtendida(SemanaClima):
    """Clase hija que añade funcionalidad extra"""
    def mostrar_detalles(self):
        """Muestra detalles adicionales"""
        print("\n--- Detalles por día ---")
        for dia in self.dias:
            print(f"{dia.nombre_dia}: {dia.temperatura}°C")

# Usar POO
semana = SemanaClimaExtendida()
semana.ingresar_datos()
semana.mostrar_detalles()
semana.mostrar_promedio()