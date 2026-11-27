
#Nombre Autor: Juan Pablo Leon Fonseca
#Grupo: 213022A_2204
"""
Problema 1: Una matriz almacena datos correspondientes a sesiones de clientes en
    una plataforma digital, con el siguiente formato por fila:
    [ID del Cliente, Duración de la sesión (en segundos), Número de clics]
    Se requiere desarrollar una herramienta que permita evaluar el nivel de
    compromiso de cada sesión.
    
Requisitos de desarrollo:
    • Datos iniciales:
        Crear una matriz con al menos 5 sesiones.
    • Módulos:
        Implementar una función que calcule la clasificación de
        compromiso de una sesión a partir de su duración y número de
        clics.
    • Lógica de negocio:
        o Clasificar como “Alto” si:
            ▪ Duración > 180 segundos y
            ▪ Clics > 8
        o Clasificar como “Bajo” si:
            ▪ Duración < 60 segundos o
            ▪ Clics < 3
            o Clasificar como “Medio” en cualquier otro caso.
        • Salida:
            Mostrar un informe que liste el ID del cliente y su clasificación
            final de compromiso.
"""


def clasificarCompromiso(duracion: int, numerosClick: int) -> str:
    if duracion > 180 and numerosClick > 8:
        return "Alto"
    elif duracion < 60 or numerosClick < 3:
        return "Bajo"
    else:
        return "Medio"

def inicioPrograma() -> None:
    
    sesionesClientes: list = [
        ["ID_1", 210, 12], 
        ["ID_2", 45, 5],  
        ["ID_3", 120, 6],   
        ["ID_4", 190, 2],  
        ["ID_5", 250, 15],  
        ["ID_6", 180, 8]   
    ]
    
    print("=== INFORME DE COMPROMISO DE CLIENTES ===")

    
    for sesion in sesionesClientes:
        idCliente, duracion, numerosClick = sesion
        compromiso: str = clasificarCompromiso(duracion, numerosClick)
        print(f"Cliente {idCliente}: Compromiso: {compromiso}")


if __name__ == "__main__":
    inicioPrograma()