"""
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Estudiante: Daniel Alejandro Rivera Ortiz
Problema 1: Análisis de compromiso en sesiones de plataforma digital
"""

# Matriz con los datos iniciales: [ID Cliente, Duración (seg), Clics]
# Se crean 5 sesiones de prueba
matriz_sesiones = [
    [101, 200, 10],  # Cumple Alto (Duracion > 180, Clics > 8)
    [102, 45, 5],    # Cumple Bajo (Duracion < 60)
    [103, 120, 4],   # Cumple Medio
    [104, 190, 2],   # Cumple Bajo (Clics < 3)
    [105, 300, 15]   # Cumple Alto
]

def clasificar_compromiso(duracion, clics):
    """
    Módulo que evalúa la duración y los clics para determinar el nivel.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz):
    """
    Procedimiento que recorre la matriz, llama a la función de clasificación
    y muestra el informe final por pantalla.
    """
    print("=========================================")
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=========================================")
    
    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado a la función
        clasificacion = clasificar_compromiso(duracion, clics)
        
        # Salida formateada
        print(f"ID Cliente: {id_cliente} | Clasificación: {clasificacion}")
        
    print("=========================================")

# Punto de entrada del programa
if __name__ == "__main__":
    generar_informe(matriz_sesiones)