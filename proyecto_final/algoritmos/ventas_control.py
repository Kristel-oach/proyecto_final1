from diseño.estilos import (
    configurar_ventana,
)
from diseño.colores import COLORES
import tkinter as tk
from tkinter import messagebox, ttk
from .funciones_excel import (
    crear_archivo_si_no_existe,
    agregar_fila,
    leer_datos_valores,
    buscar_fila_por_valor,
    actualizar_fila_por_indice,
    generar_id_venta,
    obtener_producto_por_codigo,
    actualizar_existencia_producto
)
import openpyxl

def pedir_texto(titulo, mensaje, ventana, valor_inicial=None, tipo="str"):
    dialogo = tk.Toplevel(ventana)
    dialogo.title(titulo)
    dialogo.geometry("320x160")
    dialogo.configure(bg="#E4EDF2")
    dialogo.resizable(False, False)
    dialogo.transient(ventana)
    dialogo.grab_set()

    tk.Label(dialogo, text=mensaje, bg="#E4EDF2", fg="#2E3A59", font=("Arial", 11)).pack(pady=10)

    entrada = tk.Entry(dialogo, width=30, font=("Arial", 10))
    if valor_inicial is not None:
        entrada.insert(0, str(valor_inicial))
    entrada.pack(pady=5)

    resultado = {"valor": None}

    def confirmar():
        val = entrada.get().strip()
        if tipo == "int":
            if not val.isdigit():
                messagebox.showerror("Error", "Debe ingresar un número entero")
                return
            val = int(val)
        elif tipo == "float":
            try:
                val = float(val)
            except ValueError:
                messagebox.showerror("Error", "Debe ingresar un número válido")
                return
        resultado["valor"] = val
        dialogo.destroy()

    def cancelar():
        dialogo.destroy()

    frame_btn = tk.Frame(dialogo, bg="#E4EDF2")
    frame_btn.pack(pady=10)

    tk.Button(frame_btn, text="Aceptar", command=confirmar, width=10, bg="#36BE9C", fg="#1E2A3B").grid(row=0, column=0, padx=5)
    tk.Button(frame_btn, text="Cancelar", command=cancelar, width=10, bg="#DD447A", fg="#1E2A3B").grid(row=0, column=1, padx=5)

    dialogo.wait_window()
    return resultado["valor"]


def abrir_ventas():
    crear_archivo_si_no_existe()
    ventana = tk.Toplevel()
    configurar_ventana(ventana, "Control de Ventas", "850x480")
    ventana.configure(bg="#D2DFE7")

    titulo = tk.Label(
        ventana,
        text="Control de Ventas",
        font=("Arial", 16, "bold"),
        bg="#D2DFE7",
        fg="#2E3A59"
    )
    titulo.pack(pady=15)

    frame_principal = tk.Frame(ventana, bg="#E4EDF2", bd=2, relief="ridge")
    frame_principal.pack(padx=20, pady=10, fill="both", expand=True)

    cols = ("ID_Venta", "Código Producto", "Código Cliente", "Cantidad", "Total", "Anulada")
    estilo = ttk.Style()
    estilo.configure(
        "Treeview",
        background="#F8FBFC",
        foreground="#2E3A59",
        rowheight=25,
        fieldbackground="#F8FBFC",
        font=("Arial", 10)
    )
    estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"), background="#C5D9E2")
    estilo.map("Treeview", background=[("selected", "#A7C7E7")])

    tree = ttk.Treeview(frame_principal, columns=cols, show="headings", height=14)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=120, anchor="center")
    tree.pack(padx=10, pady=10, fill="both", expand=True)

    def cargar():
        for i in tree.get_children():
            tree.delete(i)
        datos = leer_datos_valores("Ventas")
        for fila in datos:
            tree.insert("", "end", values=fila)

    def registrar_venta():
        codigo_producto = pedir_texto("Producto", "Ingrese código del producto:", ventana)
        if not codigo_producto:
            return
        producto = obtener_producto_por_codigo(codigo_producto)
        if not producto:
            messagebox.showerror("Error", "Producto no encontrado")
            return
        codigo_cliente = pedir_texto("Cliente", "Ingrese código del cliente:", ventana)
        if not codigo_cliente:
            return
        cantidad = pedir_texto("Cantidad", "Ingrese cantidad a vender:", ventana, tipo="int")
        if cantidad is None:
            return
        if cantidad > producto["Existencia"]:
            messagebox.showerror("Error", f"No hay existencia suficiente. Existencia actual: {producto['Existencia']}")
            return
        total = producto["Precio"] * cantidad
        idv = generar_id_venta()
        agregar_fila("Ventas", [idv, codigo_producto, codigo_cliente, cantidad, total, "NO"])
        nueva_existencia = producto["Existencia"] - cantidad
        actualizar_existencia_producto(codigo_producto, nueva_existencia)
        messagebox.showinfo("Éxito", f"Venta registrada. Total: {total}")
        cargar()

    def anular_venta():
        id_venta = pedir_texto("Anular", "Ingrese ID_Venta a anular:", ventana)
        if not id_venta:
            return
        fila_idx, fila_cells = buscar_fila_por_valor("Ventas", "ID_Venta", id_venta)
        if not fila_idx:
            messagebox.showerror("Error", "Venta no encontrada")
            return
        anulada_actual = fila_cells[5].value 
        if str(anulada_actual).upper() == "SI":
            messagebox.showwarning("Aviso", "Venta ya está anulada")
            return
        wb = openpyxl.load_workbook("Ventas.xlsx")
        hoja = wb["Ventas"]
        hoja.cell(row=fila_idx, column=6, value="SI")
        codigo_producto = str(fila_cells[1].value)
        cantidad = int(fila_cells[3].value)
        fila_prod_idx, prod_celdas = buscar_fila_por_valor("Inventario", "Código", codigo_producto)
        if fila_prod_idx:
            existencia_actual = int(prod_celdas[2].value)
            hoja_inv = wb["Inventario"]
            hoja_inv.cell(row=fila_prod_idx, column=3, value=existencia_actual + cantidad)
        wb.save("Ventas.xlsx")
        messagebox.showinfo("Éxito", "Venta anulada y existencia devuelta")
        cargar()

    frame_botones = tk.Frame(ventana, bg="#D2DFE7")
    frame_botones.pack(pady=12)

    estilos_botones = {
        "font": ("Arial", 10, "bold"),
        "width": 18,
        "relief": "raised",
        "bd": 1,
        "fg": "#1E2A3B"
    }

    tk.Button(frame_botones, text="Registrar venta", command=registrar_venta, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=0, column=0, padx=6, pady=5)
    tk.Button(frame_botones, text="Anular venta", command=anular_venta, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=0, column=1, padx=6, pady=5)
    tk.Button(frame_botones, text="Refrescar lista", command=cargar, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=0, column=2, padx=6, pady=5)

    cargar()
