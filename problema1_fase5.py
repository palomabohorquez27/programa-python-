# Fase 5 - Evaluación Final POA
# Fundamentos de Programación (213022) - UNAD
# Problema 1: Nivel de compromiso de sesiones de clientes

# Matriz de datos: [ID del cliente, duración (segundos), número de clics]
sesiones = [
    [101, 200, 10],
    [102, 45, 7],
    [103, 120, 5],
    [104, 300, 2],
    [105, 190, 9],
    [106, 180, 9],
    [107, 75, 3],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Medio' o 'Bajo' según la duración y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el ID y la clasificación de cada sesión."""
    print("=" * 36)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 36)
    print(f"{'ID Cliente':<12}{'Clasificación':<15}")
    print("-" * 36)
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<15}")


mostrar_informe(sesiones)
