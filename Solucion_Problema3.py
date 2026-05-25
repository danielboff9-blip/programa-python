# =====================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Carlos Daniel Márquez Morales
# Problema Seleccionado: Problema 3 - Auditoría de Inventario
# =====================================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Función lógica que determina las unidades exactas a solicitar.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_inventario(matriz_inventario):
    """
    Módulo operativo encargado de procesar la matriz y desplegar el informe.
    """
    print("\n" + "="*60)
    print("         INFORME INSTITUCIONAL DE AUDITORÍA Y PEDIDOS")
    print("="*60)
    print(f"{'Artículo':<20}{'Stock Act':<12}{'Stock Mín':<12}{'Cantidad a Pedir'}")
    print("-"*60)
    
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        cantidad_solicitada = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{stock_actual:<12}{stock_minimo:<12}{cantidad_solicitada}")
        
    print("="*60 + "\n")


def ejecutor_principal():
    """
    Controlador central del flujo del programa.
    """
    inventario_bodega = [
        ["ART-01", "Teclado Mecánico", 12, 15],  # Requiere pedido (12 < 15) -> 3
        ["ART-02", "Monitor Gamer", 8, 5],       # Suficiente (8 >= 5)   -> 0
        ["ART-03", "Mouse Óptico", 3, 10],       # Requiere pedido (3 < 10)  -> 7
        ["ART-04", "Memoria RAM 16GB", 25, 20],  # Suficiente (25 >= 20) -> 0
        ["ART-05", "Disco SSD 1TB", 4, 12]       # Requiere pedido (4 < 12)  -> 8
    ]
    
    generar_informe_inventario(inventario_bodega)


if __name__ == "__main__":
    ejecutor_principal()
