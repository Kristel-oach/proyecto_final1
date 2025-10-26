from diseño.estilos import (
    configurar_ventana, 
    crear_titulo, 
    crear_boton, 
    crear_frame,
)
from diseño.colores import COLORES

import tkinter as tk
from tkinter import messagebox
from .funciones_excel import crear_archivo_si_no_existe, leer_datos_valores
from .enviar_correo import enviar_mensaje
import openpyxl
from docx import Document
import os


def pedir_texto(titulo, mensaje, ventana, valor_inicial=None):
    dialogo = tk.Toplevel(ventana)
    dialogo.title(titulo)
    dialogo.geometry("320x160")
    dialogo.configure(bg="#E4EDF2")
    dialogo.resizable(False, False)
    dialogo.transient(ventana)
    dialogo.grab_set()

    tk.Label(dialogo, text=mensaje, bg="#E4EDF2", fg="#2E3A59", font=("Arial", 11)).pack(pady=10)

    entrada = tk.Entry(dialogo, width=30, font=("Arial", 10))
    if valor_inicial:
        entrada.insert(0, valor_inicial)
    entrada.pack(pady=5)

    resultado = {"valor": None}

    def confirmar():
        resultado["valor"] = entrada.get().strip()
        dialogo.destroy()

    def cancelar():
        dialogo.destroy()

    frame_btn = tk.Frame(dialogo, bg="#E4EDF2")
    frame_btn.pack(pady=10)

    tk.Button(frame_btn, text="Aceptar", command=confirmar, width=10, bg="#36BE9C", fg="#1E2A3B").grid(row=0, column=0, padx=5)
    tk.Button(frame_btn, text="Cancelar", command=cancelar, width=10, bg="#DD447A", fg="#1E2A3B").grid(row=0, column=1, padx=5)

    dialogo.wait_window()
    return resultado["valor"]


def abrir_reportes():
    crear_archivo_si_no_existe()

    ventana = tk.Toplevel()
    configurar_ventana(ventana, "Generar Reportes", "400x300")
    ventana.configure(bg="#D2DFE7")

    tk.Label(ventana, text="Seleccione tipo de reporte:", font=("Arial", 12, "bold"), bg="#D2DFE7", fg="#2E3A59").pack(pady=10)

    crear_boton(ventana, "Ventas por Cliente", lambda: seleccionar_formato(ventana, "cliente"), ancho=30).pack(pady=6)
    crear_boton(ventana, "Ventas por Producto", lambda: seleccionar_formato(ventana, "producto"), ancho=30).pack(pady=6)
    crear_boton(ventana, "Cerrar", ventana.destroy, ancho=20, estilo="peligro").pack(pady=10)


def seleccionar_formato(ventana_principal, tipo_reporte):
    formato = pedir_texto("Formato", "¿Deseas el reporte en 'excel' o 'word'?", ventana_principal)
    
    if not formato or formato.lower() not in ["excel", "word"]:
        messagebox.showerror("Error", "Formato no válido. Escribe 'excel' o 'word'.")
        return

    if tipo_reporte == "cliente":
        nombre_archivo = generar_ventas_por_cliente(formato.lower())
    else:
        nombre_archivo = generar_ventas_por_producto(formato.lower())

    if nombre_archivo:
        pedir_destinatario(ventana_principal, nombre_archivo)


def pedir_destinatario(ventana_principal, nombre_archivo):
    correo = pedir_texto("Enviar reporte", "Escribe el correo del destinatario:", ventana_principal)
    if not correo:
        messagebox.showinfo("Cancelado", "No se ingresó correo.")
        return

    asunto = "Reporte de Ventas"
    cuerpo = "Adjunto encontrarás el reporte solicitado."
    titulo = "Reporte de Ventas"
    ruta = os.path.join(os.getcwd(), "algoritmos")

    try:
        enviar_mensaje(asunto, cuerpo, correo, titulo, nombre_archivo, ruta)
        messagebox.showinfo("Éxito", f"Correo enviado a {correo}")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo enviar el correo:\n{e}")


def filtrar_ventas_no_anuladas():
    datos = leer_datos_valores("Ventas")
    return [fila for fila in datos if str(fila[5]).upper() != "SI"]

 
def generar_ventas_por_cliente(formato="excel"):
    ventas = filtrar_ventas_no_anuladas()
    resumen = {}

    for fila in ventas:
        cliente = fila[2]
        total = float(fila[4])
        resumen[cliente] = resumen.get(cliente, 0) + total

    ruta = os.path.join(os.getcwd(), "algoritmos")

    if formato == "excel":
        nombre = "reporte_ventas_por_cliente.xlsx"
        wb = openpyxl.Workbook()
        hoja = wb.active
        hoja.title = "VentasPorCliente"
        hoja.append(["Código Cliente", "Total Ventas"])
        for cli, tot in resumen.items():
            hoja.append([cli, tot])
        wb.save(os.path.join(ruta, nombre))
    else:
        nombre = "reporte_ventas_por_cliente.docx"
        doc = Document()
        doc.add_heading("Ventas por Cliente", level=1)
        for cli, tot in resumen.items():
            doc.add_paragraph(f"Código Cliente: {cli} - Total: {tot}")
        doc.save(os.path.join(ruta, nombre))

    messagebox.showinfo("Reporte generado", f"Reporte guardado en:\n{os.path.abspath(os.path.join(ruta, nombre))}")
    return nombre


def generar_ventas_por_producto(formato="excel"):
    ventas = filtrar_ventas_no_anuladas()
    resumen = {}

    for fila in ventas:
        producto = fila[1]
        total = float(fila[4])
        resumen[producto] = resumen.get(producto, 0) + total

    ruta = os.path.join(os.getcwd(), "algoritmos")

    if formato == "excel":
        nombre = "reporte_ventas_por_producto.xlsx"
        wb = openpyxl.Workbook()
        hoja = wb.active
        hoja.title = "VentasPorProducto"
        hoja.append(["Código Producto", "Total Ventas"])
        for prod, tot in resumen.items():
            hoja.append([prod, tot])
        wb.save(os.path.join(ruta, nombre))
    else:
        nombre = "reporte_ventas_por_producto.docx"
        doc = Document()
        doc.add_heading("Ventas por Producto", level=1)
        for prod, tot in resumen.items():
            doc.add_paragraph(f"Código Producto: {prod} - Total: {tot}")
        doc.save(os.path.join(ruta, nombre))

    messagebox.showinfo("Reporte generado", f"Reporte guardado en:\n{os.path.abspath(os.path.join(ruta, nombre))}")
    return nombre
