"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital.

Cada fila de la matriz tiene el formato:
[ID del Cliente, Duración de la sesión (segundos), Número de clics]
"""

# ---------- Constantes de la lógica de negocio ----------
DURACION_ALTA = 180   # segundos: Alto si la duración es mayor a este valor
CLICS_ALTOS = 8       # clics: Alto si los clics son mayores a este valor
DURACION_BAJA = 60    # segundos: Bajo si la duración es menor a este valor
CLICS_BAJOS = 3       # clics: Bajo si los clics son menores a este valor

# ---------- Datos iniciales (matriz con 7 sesiones) ----------
sesiones = [
    ["C001", 240, 12],   # duración alta y muchos clics -> Alto
    ["C002", 45, 10],    # duración menor a 60          -> Bajo
    ["C003", 150, 6],    # valores intermedios          -> Medio
    ["C004", 200, 2],    # pocos clics (< 3)            -> Bajo
    ["C005", 181, 9],    # justo por encima de los umbrales -> Alto
    ["C006", 180, 8],    # justo en el límite (no es > )    -> Medio
    ["C007", 300, 5],    # duración alta pero clics medios  -> Medio
]


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración (s) y los clics de una sesión."""
    if duracion < 0 or clics < 0:
        raise ValueError("La duración y los clics no pueden ser negativos.")
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    return "Medio"


def mostrar_informe(matriz):
    """Imprime el ID de cada cliente con su clasificación de compromiso."""
    print("INFORME DE COMPROMISO DE SESIONES")
    print("-" * 36)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 36)
    for id_cliente, duracion, clics in matriz:
        print(f"{id_cliente:<12}{clasificar_compromiso(duracion, clics):<12}")


def main():
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
