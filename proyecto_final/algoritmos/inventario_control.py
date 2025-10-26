from diseño.estilos import (
    configurar_ventana, 
    crear_titulo, 
    crear_boton, 
    crear_frame,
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
    eliminar_fila_por_indice
)


def pedir_texto(titulo, mensaje, ventana, valor_inicial=None, tipo="str"):
    """Reemplazo visual para simpledialog con estilo pastel."""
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


def abrir_inventario():
    crear_archivo_si_no_existe()
    ventana = tk.Toplevel()
    configurar_ventana(ventana, "Control de Inventario", "750x480")
    ventana.configure(bg="#D2DFE7")

  
    titulo = tk.Label(
        ventana,
        text="Control de Inventario",
        font=("Arial", 16, "bold"),
        bg="#D2DFE7",
        fg="#2E3A59"
    )
    titulo.pack(pady=15)

   
    frame_principal = tk.Frame(ventana, bg="#E4EDF2", bd=2, relief="ridge")
    frame_principal.pack(padx=20, pady=10, fill="both", expand=True)

   
    cols = ("Código", "Nombre", "Existencia", "Proveedor", "Precio")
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

    tree = ttk.Treeview(frame_principal, columns=cols, show="headings", height=12)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=130, anchor="center")
    tree.pack(padx=10, pady=10, fill="both", expand=True)

   
    def cargar_lista():
        for i in tree.get_children():
            tree.delete(i)
        datos = leer_datos_valores("Inventario")
        for fila in datos:
            tree.insert("", "end", values=fila)

    def crear_producto():
        codigo = pedir_texto("Código", "Ingrese código del producto:", ventana)
        if not codigo:
            return
        fila_idx, _ = buscar_fila_por_valor("Inventario", "Código", codigo)
        if fila_idx:
            messagebox.showerror("Error", "Código ya existe")
            return
        nombre = pedir_texto("Nombre", "Ingrese nombre:", ventana)
        existencia = pedir_texto("Existencia", "Ingrese existencia (entero):", ventana, tipo="int")
        proveedor = pedir_texto("Proveedor", "Ingrese proveedor:", ventana)
        precio = pedir_texto("Precio", "Ingrese precio (ej. 25.50):", ventana, tipo="float")
        if None in (nombre, existencia, proveedor, precio):
            messagebox.showwarning("Cancelado", "Operación cancelada o datos incompletos")
            return
        agregar_fila("Inventario", [codigo, nombre, existencia, proveedor, precio])
        messagebox.showinfo("Éxito", "Producto creado correctamente")
        cargar_lista()

    def editar_producto():
        codigo = pedir_texto("Editar", "Ingrese código del producto:", ventana)
        if not codigo:
            return
        fila_idx, celdas = buscar_fila_por_valor("Inventario", "Código", codigo)
        if not fila_idx:
            messagebox.showerror("Error", "Código no encontrado")
            return
        nombre_actual = celdas[1].value
        existencia_actual = celdas[2].value
        proveedor_actual = celdas[3].value
        precio_actual = celdas[4].value

        nombre = pedir_texto("Nombre", "Nombre:", ventana, valor_inicial=nombre_actual)
        existencia = pedir_texto("Existencia", "Existencia:", ventana, valor_inicial=int(existencia_actual), tipo="int")
        proveedor = pedir_texto("Proveedor", "Proveedor:", ventana, valor_inicial=proveedor_actual)
        precio = pedir_texto("Precio", "Precio:", ventana, valor_inicial=float(precio_actual), tipo="float")
        if None in (nombre, existencia, proveedor, precio):
            messagebox.showwarning("Cancelado", "Operación cancelada")
            return
        actualizar_fila_por_indice("Inventario", fila_idx, [codigo, nombre, existencia, proveedor, precio])
        messagebox.showinfo("Éxito", "Producto actualizado correctamente")
        cargar_lista()

    def eliminar_producto():
        codigo = pedir_texto("Eliminar", "Ingrese código del producto a eliminar:", ventana)
        if not codigo:
            return
        fila_idx, _ = buscar_fila_por_valor("Inventario", "Código", codigo)
        if not fila_idx:
            messagebox.showerror("Error", "Código no encontrado")
            return
        confirmar = messagebox.askyesno("Confirmar", "¿Seguro que desea eliminar el producto?")
        if confirmar:
            eliminar_fila_por_indice("Inventario", fila_idx)
            messagebox.showinfo("Eliminado", "Producto eliminado correctamente")
            cargar_lista()

   
    frame_botones = tk.Frame(ventana, bg="#D2DFE7")
    frame_botones.pack(pady=12)

    estilos_botones = {
        "font": ("Arial", 10, "bold"),
        "width": 15,
        "relief": "raised",
        "bd": 1,
        "fg": "#1E2A3B"
    }

    tk.Button(frame_botones, text="Crear producto", command=crear_producto, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=0, column=0, padx=8, pady=5)
    tk.Button(frame_botones, text="Editar producto", command=editar_producto, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=0, column=1, padx=8, pady=5)
    tk.Button(frame_botones, text="Eliminar producto", command=eliminar_producto, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=0, column=2, padx=8, pady=5)
    tk.Button(frame_botones, text="Refrescar lista", command=cargar_lista, bg="#80B6A6", activebackground="#A0C897", **estilos_botones).grid(row=1, column=1, pady=8)

    cargar_lista()
