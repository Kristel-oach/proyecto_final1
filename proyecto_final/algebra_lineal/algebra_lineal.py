from diseño.estilos import (
    configurar_ventana,
    crear_titulo,
    crear_boton,
    crear_frame,
)
from diseño.colores import COLORES
from diseño.fuentes import configurar_fuente

import tkinter as tk
from tkinter import messagebox, Toplevel
import numpy as np

def ventana_instrucciones(parent, titulo, texto, callback):
    win = Toplevel(parent)
    configurar_ventana(win, titulo, "380x250")
    win.configure(bg=COLORES.get("fondo"))

    crear_titulo(win, titulo).pack(pady=10)

    frame = crear_frame(win)
    frame.pack(pady=10)

    label = tk.Label(
        frame,
        text=texto,
        wraplength=340,
        justify="left",
        bg=COLORES.get("fondo"),
        fg=COLORES.get("texto_oscuro", "black")
    )
    configurar_fuente(label, "normal")
    label.pack(pady=10)

    crear_boton(frame, "Siguiente", lambda: (win.destroy(), callback()), ancho=20).pack(pady=10)
    win.grab_set()
    win.wait_window()

def ventana_resultado(parent, titulo, pasos, resultado):
    win = Toplevel(parent)
    configurar_ventana(win, titulo, "380x350")
    win.configure(bg=COLORES.get("fondo"))

    crear_titulo(win, titulo).pack(pady=15)

    frame = crear_frame(win)
    frame.pack(pady=10)

    texto = "\n".join(pasos) + f"\n\nResultado final:\n{resultado}"
    label = tk.Label(frame, text=texto, justify="left", wraplength=340,
                     bg=COLORES.get("fondo"), fg=COLORES.get("texto_oscuro", "black"))
    configurar_fuente(label, "normal")
    label.pack(pady=10)

    crear_boton(frame, "Volver", win.destroy, ancho=20).pack(pady=10)


def ventana_pedir_matriz(parent, titulo, n, callback):
    win = Toplevel(parent)
    configurar_ventana(win, titulo, "360x{}" .format(80 + 50 * n))
    win.configure(bg=COLORES.get("fondo"))

    crear_titulo(win, titulo).pack(pady=10)
    frame = crear_frame(win)
    frame.pack(pady=10)

    entradas = []
    for i in range(n):
        tk.Label(frame, text=f"Fila {i+1} (separar números con comas):",
                 bg=COLORES.get("fondo"), fg=COLORES.get("texto_oscuro", "black")).pack()
        entry = tk.Entry(frame, width=25)
        entry.pack(pady=2)
        entradas.append(entry)

    def enviar():
        try:
            matriz = [list(map(float, e.get().split(','))) for e in entradas]
            win.destroy()
            callback(np.array(matriz))
        except:
            messagebox.showerror("Error", "Valores inválidos, ingrese números separados por comas.")

    crear_boton(frame, "Aceptar", enviar, ancho=20).pack(pady=10)


def inversa(parent):
    def pedir_tamano():
        win = Toplevel(parent)
        configurar_ventana(win, "Tamaño matriz", "300x150")
        win.configure(bg=COLORES.get("fondo"))

        crear_titulo(win, "Ingrese tamaño n x n").pack(pady=10)
        frame = crear_frame(win)
        frame.pack(pady=10)

        entry = tk.Entry(frame, width=10)
        entry.pack(pady=5)

        def aceptar():
            try:
                n = int(entry.get())
                if n <= 0:
                    raise ValueError
                win.destroy()
                ventana_pedir_matriz(parent, "Ingrese matriz A", n, calcular_inversa)
            except:
                messagebox.showerror("Error", "Ingrese un número entero válido.")

        crear_boton(frame, "Aceptar", aceptar, ancho=18).pack(pady=5)

    def calcular_inversa(A):
        try:
            inv = np.linalg.inv(A)
            ventana_resultado(parent, "Inversa de Matriz", [f"Matriz A:\n{A}"], np.round(inv, 4))
        except:
            messagebox.showerror("Error", "La matriz no tiene inversa.")

    ventana_instrucciones(
        parent,
        "Cómo ingresar datos",
        "1️ Ingresa el tamaño n (ej. 3 para una matriz 3x3)\n"
        "2️ Luego escribe cada fila separando los números con comas.\n"
        "   Ejemplo: 2,1,3",
        pedir_tamano
    )


def multiplicar(parent):
    def pedir_dimensiones():
        win = Toplevel(parent)
        configurar_ventana(win, "Dimensiones", "320x200")
        win.configure(bg=COLORES.get("fondo"))

        crear_titulo(win, "Ingrese dimensiones de matrices").pack(pady=10)
        frame = crear_frame(win)
        frame.pack(pady=10)

        tk.Label(frame, text="Filas de A:", bg=COLORES.get("fondo"), fg=COLORES.get("texto_oscuro")).pack()
        entry_m = tk.Entry(frame, width=10)
        entry_m.pack(pady=2)

        tk.Label(frame, text="Columnas de A / Filas de B:", bg=COLORES.get("fondo"), fg=COLORES.get("texto_oscuro")).pack()
        entry_n = tk.Entry(frame, width=10)
        entry_n.pack(pady=2)

        tk.Label(frame, text="Columnas de B:", bg=COLORES.get("fondo"), fg=COLORES.get("texto_oscuro")).pack()
        entry_p = tk.Entry(frame, width=10)
        entry_p.pack(pady=2)

        def aceptar():
            try:
                m, n, p = int(entry_m.get()), int(entry_n.get()), int(entry_p.get())
                if min(m, n, p) <= 0:
                    raise ValueError
                win.destroy()
                ventana_pedir_matriz(parent, "Matriz A", m, lambda A: ventana_pedir_matriz(parent, "Matriz B", n, lambda B: calcular_multiplicacion(A, B)))
            except:
                messagebox.showerror("Error", "Ingrese números enteros válidos.")

        crear_boton(frame, "Aceptar", aceptar, ancho=18).pack(pady=10)

    def calcular_multiplicacion(A, B):
        try:
            C = np.dot(A, B)
            ventana_resultado(parent, "Multiplicación de Matrices", [f"Matriz A:\n{A}", f"Matriz B:\n{B}"], np.round(C, 3))
        except:
            messagebox.showerror("Error", "Dimensiones incompatibles.")

    ventana_instrucciones(
        parent,
        "Cómo ingresar datos",
        "1️ Ingresa las dimensiones de las matrices A y B.\n"
        "2️ Escribe cada fila separando los números con comas.\n"
        "3️ Las dimensiones pueden ser 3x2, 2x3 o similares.\n"
        "   Ejemplo: 1,2,3",
        pedir_dimensiones
    )


def sistemas(parent):
    def pedir_tamano():
        win = Toplevel(parent)
        configurar_ventana(win, "Tamaño sistema", "300x150")
        win.configure(bg=COLORES.get("fondo"))

        crear_titulo(win, "Ingrese número de ecuaciones").pack(pady=10)
        frame = crear_frame(win)
        frame.pack(pady=10)

        entry = tk.Entry(frame, width=10)
        entry.pack(pady=5)

        def aceptar():
            try:
                n = int(entry.get())
                if n <= 0:
                    raise ValueError
                win.destroy()
                ventana_seleccionar_metodo(n)
            except:
                messagebox.showerror("Error", "Ingrese un número entero válido.")

        crear_boton(frame, "Aceptar", aceptar, ancho=18).pack(pady=5)

    def ventana_seleccionar_metodo(n):
        win = Toplevel(parent)
        configurar_ventana(win, "Método", "260x180")
        win.configure(bg=COLORES.get("fondo"))

        crear_titulo(win, "Seleccione método").pack(pady=10)
        frame = crear_frame(win)
        frame.pack(pady=10)

        metodo = tk.StringVar()

        crear_boton(frame, "Cramer", lambda: (metodo.set("cramer"), win.destroy()), ancho=18).pack(pady=5)
        crear_boton(frame, "Gauss", lambda: (metodo.set("gauss"), win.destroy()), ancho=18).pack(pady=5)

        win.grab_set()
        win.wait_window()

        if not metodo.get():
            return

        ventana_pedir_matriz(parent, "Matriz A", n, lambda A: ventana_pedir_vector(parent, n, lambda b: calcular_sistema(A, b, metodo.get())))

    def ventana_pedir_vector(parent, n, callback):
        win = Toplevel(parent)
        configurar_ventana(win, "Vector b", "360x{}".format(80 + 50 * n))
        win.configure(bg=COLORES.get("fondo"))

        crear_titulo(win, "Ingrese vector b").pack(pady=10)
        frame = crear_frame(win)
        frame.pack(pady=10)

        entradas = []
        for i in range(n):
            tk.Label(frame, text=f"b[{i+1}]:", bg=COLORES.get("fondo"), fg=COLORES.get("texto_oscuro")).pack()
            entry = tk.Entry(frame, width=20)
            entry.pack(pady=2)
            entradas.append(entry)

        def aceptar():
            try:
                b = np.array([float(e.get()) for e in entradas])
                win.destroy()
                callback(b)
            except:
                messagebox.showerror("Error", "Ingrese valores válidos.")

        crear_boton(frame, "Aceptar", aceptar, ancho=18).pack(pady=10)

    def calcular_sistema(A, b, metodo):
        pasos = [f"A:\n{A}\nb:\n{b}"]

        rangoA = np.linalg.matrix_rank(A)
        rangoAb = np.linalg.matrix_rank(np.column_stack((A, b)))

        if rangoA == rangoAb == len(A):
            tipo_solucion = "Solución única"
        elif rangoA == rangoAb < len(A):
            tipo_solucion = "Infinitas soluciones"
        else:
            tipo_solucion = "Sin solución"

        if metodo == "cramer":
            detA = np.linalg.det(A)
            if detA == 0:
                return messagebox.showerror("Error", "Det(A)=0, sin solución única.")
            sol = [np.linalg.det(np.column_stack((A[:, :i], b, A[:, i+1:]))) / detA for i in range(len(A))]
        else:
            M = np.hstack([A, b.reshape(-1, 1)])
            for i in range(len(A)):
                if M[i, i] == 0:
                    continue
                M[i] = M[i] / M[i, i]
                for j in range(len(A)):
                    if i != j:
                        M[j] -= M[j, i] * M[i]
                pasos.append(f"Iteración {i+1}:\n{np.round(M, 3)}")
            sol = M[:, -1]

        resultado_texto = "\n".join([f"x{i+1} = {round(val, 3)}" for i, val in enumerate(sol)])
        resultado_texto += f"\n\nTipo de solución: {tipo_solucion}"
        ventana_resultado(parent, f"Sistema por {metodo.capitalize()}", pasos, resultado_texto)

    ventana_instrucciones(
        parent,
        "Cómo ingresar datos",
        "1️ Indica el número de ecuaciones (n).\n"
        "2️ Elige el método: Cramer o Gauss.\n"
        "3️ Ingresa las filas de A separadas por comas.\n"
        "4️ Luego escribe los valores de b.\n"
        "   Ejemplo: 8,4,2",
        pedir_tamano
    )

def abrir_algebra_lineal(parent):
    ventana = Toplevel(parent)
    configurar_ventana(ventana, "Álgebra Lineal", "360x320")
    ventana.configure(bg=COLORES.get("fondo"))

    crear_titulo(ventana, "Menú Álgebra Lineal").pack(pady=15)

    frame = crear_frame(ventana)
    frame.pack(pady=10)

    opciones = [
        ("Inversa de Matriz", lambda: inversa(ventana)),
        ("Multiplicación de Matrices", lambda: multiplicar(ventana)),
        ("Resolver Sistema", lambda: sistemas(ventana))
    ]

    for texto, func in opciones:
        crear_boton(frame, texto, func, ancho=28).pack(pady=5)

    crear_boton(frame, "Volver", ventana.destroy, estilo="secundario", ancho=25).pack(pady=12)