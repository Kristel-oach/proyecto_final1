from diseño.estilos import (
    configurar_ventana, 
    crear_titulo, 
    crear_subtitulo, 
    crear_boton, 
    crear_frame,
    crear_frame_botones,
    configurar_treeview
)
from diseño.componentes import crear_frame_con_titulo, crear_boton_icono, crear_separador
from diseño.fuentes import configurar_fuente
from diseño.colores import COLORES

import openpyxl
import os

EXCEL_FILE = "Ventas.xlsx"

def crear_archivo_si_no_existe():
    if not os.path.exists(EXCEL_FILE):
        wb = openpyxl.Workbook()
    
        hoja_inv = wb.active
        hoja_inv.title = "Inventario"
        hoja_inv.append(["Código", "Nombre", "Existencia", "Proveedor", "Precio"])
        hoja_cli = wb.create_sheet("Clientes")
        hoja_cli.append(["Código", "Nombre", "Dirección"])
        hoja_ven = wb.create_sheet("Ventas")
        hoja_ven.append(["ID_Venta", "Código Producto", "Código Cliente", "Cantidad", "Total", "Anulada"])
        wb.save(EXCEL_FILE)

def leer_todas_las_filas(hoja_nombre):
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb[hoja_nombre]
    return list(hoja.iter_rows(min_row=2, values_only=False))  

def leer_datos_valores(hoja_nombre):
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb[hoja_nombre]
    datos = []
    for fila in hoja.iter_rows(min_row=2, values_only=True):
        datos.append(fila)
    return datos

def buscar_fila_por_valor(hoja_nombre, columna_nombre, valor_buscar):
    """
    Retorna (fila_index, fila_cells) donde fila_index es el índice de la fila (1-based).
    Si no encuentra, retorna (None, None).
    """
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb[hoja_nombre]
   
    header = [cell.value for cell in hoja[1]]
    try:
        col_index = header.index(columna_nombre) + 1
    except ValueError:
        return None, None
    for i in range(2, hoja.max_row + 1):
        cell = hoja.cell(row=i, column=col_index)
        if str(cell.value) == str(valor_buscar):
            return i, hoja[i]
    return None, None

def agregar_fila(hoja_nombre, lista_valores):
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb[hoja_nombre]
    hoja.append(lista_valores)
    wb.save(EXCEL_FILE)

def actualizar_fila_por_indice(hoja_nombre, fila_indice, lista_valores):
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb[hoja_nombre]
    for col, val in enumerate(lista_valores, start=1):
        hoja.cell(row=fila_indice, column=col, value=val)
    wb.save(EXCEL_FILE)

def eliminar_fila_por_indice(hoja_nombre, fila_indice):
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb[hoja_nombre]
    hoja.delete_rows(fila_indice, 1)
    wb.save(EXCEL_FILE)

def generar_id_venta():
    crear_archivo_si_no_existe()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb["Ventas"]
    ultimo = hoja.max_row
    return ultimo  

def obtener_producto_por_codigo(codigo):
    crear_archivo_si_no_existe()
    datos = leer_datos_valores("Inventario")
    for fila in datos:
        if str(fila[0]) == str(codigo):
          
            return {
                "Código": fila[0],
                "Nombre": fila[1],
                "Existencia": int(fila[2]),
                "Proveedor": fila[3],
                "Precio": float(fila[4])
            }
    return None

def actualizar_existencia_producto(codigo, nueva_existencia):
    fila_idx, _ = buscar_fila_por_valor("Inventario", "Código", codigo)
    if fila_idx is None:
        return False
    wb = openpyxl.load_workbook(EXCEL_FILE)
    hoja = wb["Inventario"]
    hoja.cell(row=fila_idx, column=3, value=int(nueva_existencia))  
    wb.save(EXCEL_FILE)
    return True
