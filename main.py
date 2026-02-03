from fastmcp import FastMCP
from pathlib import Path
import csv
from datetime import datetime

mcp = FastMCP('Gastos MCP')

@mcp.tool
def agregar_gasto(fecha: str, categoria: str, cantidad: float, metodo_de_pago: str):
    """Agrega un nuevo gasto al archivo 'gastos.csv'.
    
    Validacions basicas:
    - fecha en formato YYYY-MM-DD
    - categoria y metodo de pago no vacíos
    - cantidad > 0
    Devuelve mensaje indicando exito o error encontraod.
    """
    #Ruta relativa al archivo gasts.csv(en le mismo directorio que ste archivo)
    csv_path = Path(__file__).parent / 'gastos.csv'
    #validaciones
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
    except Exception:
        return 'Error: La fecha debe estar en formato YYYY-MM-DD.'
    if not categoria or not categoria.strip():
        return 'Error: La categoria no puede estar vacia.'
    try:
        cantidad_val = float(cantidad)
    except Exception:
        return f"cantidad invalida: '{cantidad}'. debe ser un numero."
    if cantidad_val <= 0:
        return 'Error: La cantidad debe ser un numero positivo.'
    if not metodo_de_pago or not metodo_de_pago.strip():
        return 'Error: El metodo de pago no puede estar vacio.' 
    
    # Verificar si el archivo existe
    file_exists = csv_path.exists()

    try:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open('a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Escribir encabezados si el archivo no existia
            if not file_exists:
                writer.writerow(['Fecha', 'Categoria', 'Cantidad', 'Metodo de Pago'])
            writer.writerow([fecha, categoria.strip(), f"{cantidad_val:.2f}", metodo_de_pago.strip()])
    except Exception as e:
        return f'Error al escribir en el archivo: {e}'
    
    return f'Gasto agregado exitosamente: {fecha}, {categoria.strip()}, {cantidad_val:.2f}, {metodo_de_pago.strip()}'

@mcp.resource('resource://gastos')
def datos_de_gastos():
    return 'Todos tus datos'

@mcp.prompt
def promp_agregar_gasto():
    return'Usa la herramienta agregar_gasto para registrar un nuevo gasto con'



if __name__ == "__main__":
    mcp.run()
