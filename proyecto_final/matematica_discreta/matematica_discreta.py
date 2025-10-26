from diseño.estilos import (
    configurar_ventana,
    crear_titulo,
    crear_boton,
    crear_frame,
)
from diseño.colores import COLORES
from diseño.fuentes import configurar_fuente

import tkinter as tk
from tkinter import Toplevel
import math

def ventana_resultado(parent, titulo, texto):
    win = Toplevel(parent)
    configurar_ventana(win, titulo, "360x250")
    win.configure(bg="#DDE7F0")

    crear_titulo(win, titulo).pack(pady=10)

    frame = crear_frame(win)
    frame.pack(pady=10, padx=10)

    label = tk.Label(frame, text=texto, bg="#E4EDF2", fg="#2E3A59", justify="left", wraplength=320)
    configurar_fuente(label, "normal")
    label.pack(pady=10)

    crear_boton(frame, "Cerrar", win.destroy, ancho=18).pack(pady=10)


def calcular_cp(tipo, repeticion, n, r, parent):
    try:
        n = int(n)
        r = int(r)
        if tipo == "Combinaciones":
            if repeticion == "Con repetición":
                resultado = math.comb(n + r - 1, r)
            else:
                resultado = math.comb(n, r)
        else:
            if repeticion == "Con repetición":
                resultado = n ** r
            else:
                resultado = math.perm(n, r)
        ventana_resultado(parent, "Resultado", f"{tipo} {repeticion} = {resultado}")
    except ValueError:
        ventana_resultado(parent, "Error", "Ingrese valores numéricos válidos")


def calcular_mcd(x, y, parent):
    try:
        x = int(x)
        y = int(y)
        while y:
            x, y = y, x % y
        ventana_resultado(parent, "Resultado", f"MCD = {x}")
    except ValueError:
        ventana_resultado(parent, "Error", "Ingrese valores numéricos válidos")


def calcular_conjuntos(a, b, operacion, parent):
    A = a.split(",")
    B = b.split(",")

    if operacion == "Unión":
        resultado = []
        for elem in A + B:
            if elem not in resultado:
                resultado.append(elem)
    elif operacion == "Intersección":
        resultado = [elem for elem in A if elem in B]
    else:
        resultado = [elem for elem in A if elem not in B]

    ventana_resultado(parent, "Resultado", f"Resultado = {resultado}")


def ventana_cp(parent):
    ventana = Toplevel(parent)
    configurar_ventana(ventana, "Combinaciones o Permutaciones", "360x300")
    ventana.configure(bg="#DDE7F0")

    tipo = tk.StringVar(value="Combinaciones")
    rep = tk.StringVar(value="Sin repetición")

    crear_titulo(ventana, "Combinaciones / Permutaciones").pack(pady=10)

    frame = crear_frame(ventana)
    frame.pack(pady=10)

    tk.Label(frame, text="Seleccione tipo:", bg="#E4EDF2", fg="#2E3A59").pack()
    tk.Radiobutton(frame, text="Combinaciones", variable=tipo, value="Combinaciones", bg="#E4EDF2").pack(anchor="w")
    tk.Radiobutton(frame, text="Permutaciones", variable=tipo, value="Permutaciones", bg="#E4EDF2").pack(anchor="w")

    tk.Label(frame, text="Seleccione modo:", bg="#E4EDF2", fg="#2E3A59").pack(pady=5)
    tk.Radiobutton(frame, text="Con repetición", variable=rep, value="Con repetición", bg="#E4EDF2").pack(anchor="w")
    tk.Radiobutton(frame, text="Sin repetición", variable=rep, value="Sin repetición", bg="#E4EDF2").pack(anchor="w")

    tk.Label(frame, text="Ingrese n:", bg="#E4EDF2", fg="#2E3A59").pack(pady=2)
    n_entry = tk.Entry(frame, width=15)
    n_entry.pack()

    tk.Label(frame, text="Ingrese r:", bg="#E4EDF2", fg="#2E3A59").pack(pady=2)
    r_entry = tk.Entry(frame, width=15)
    r_entry.pack()

    crear_boton(frame, "Calcular", lambda: calcular_cp(tipo.get(), rep.get(), n_entry.get(), r_entry.get(), ventana), ancho=18).pack(pady=10)
    crear_boton(frame, "Volver", ventana.destroy, estilo="secundario", ancho=25).pack(pady=12)


def ventana_conjuntos(parent):
    ventana = Toplevel(parent)
    configurar_ventana(ventana, "Teoría de Conjuntos", "360x300")
    ventana.configure(bg="#DDE7F0")

    crear_titulo(ventana, "Teoría de Conjuntos").pack(pady=10)

    frame = crear_frame(ventana)
    frame.pack(pady=10)

    tk.Label(frame, text="Conjunto A (separa con comas):", bg="#E4EDF2", fg="#2E3A59").pack(pady=2)
    a_entry = tk.Entry(frame, width=20)
    a_entry.pack()

    tk.Label(frame, text="Conjunto B (separa con comas):", bg="#E4EDF2", fg="#2E3A59").pack(pady=2)
    b_entry = tk.Entry(frame, width=20)
    b_entry.pack()

    tk.Label(frame, text="Seleccione operación:", bg="#E4EDF2", fg="#2E3A59").pack(pady=5)
    operacion = tk.StringVar(value="Unión")
    for texto in ["Unión", "Intersección", "Diferencia"]:
        tk.Radiobutton(frame, text=texto, variable=operacion, value=texto, bg="#E4EDF2").pack(anchor="w")

    crear_boton(frame, "Calcular", lambda: calcular_conjuntos(a_entry.get(), b_entry.get(), operacion.get(), ventana), ancho=18).pack(pady=10)
    crear_boton(frame, "Volver", ventana.destroy, estilo="secundario", ancho=25).pack(pady=12)


def ventana_euclides(parent):
    ventana = Toplevel(parent)
    configurar_ventana(ventana, "Algoritmo de Euclides", "360x220")
    ventana.configure(bg="#DDE7F0")

    crear_titulo(ventana, "Algoritmo de Euclides").pack(pady=10)

    frame = crear_frame(ventana)
    frame.pack(pady=10)

    tk.Label(frame, text="Ingrese X:", bg="#E4EDF2", fg="#2E3A59").pack(pady=2)
    x_entry = tk.Entry(frame, width=15)
    x_entry.pack()

    tk.Label(frame, text="Ingrese Y:", bg="#E4EDF2", fg="#2E3A59").pack(pady=2)
    y_entry = tk.Entry(frame, width=15)
    y_entry.pack()

    crear_boton(frame, "Calcular MCD", lambda: calcular_mcd(x_entry.get(), y_entry.get(), ventana), ancho=18).pack(pady=10)
    crear_boton(frame, "Volver", ventana.destroy, estilo="secundario", ancho=25).pack(pady=12)


def abrir_matematica_discreta(parent):
    ventana = Toplevel(parent)
    configurar_ventana(ventana, "Matemática Discreta", "380x380")
    ventana.configure(bg="#DDE7F0")

    crear_titulo(ventana, "Matemática Discreta").pack(pady=12)

    frame = crear_frame(ventana)
    frame.pack(pady=10, fill="both", expand=True)

    crear_boton(frame, "Combinaciones o Permutaciones", lambda: ventana_cp(ventana), ancho=28).pack(pady=5)
    crear_boton(frame, "Teoría de Conjuntos", lambda: ventana_conjuntos(ventana), ancho=28).pack(pady=5)
    crear_boton(frame, "Algoritmo de Euclides", lambda: ventana_euclides(ventana), ancho=28).pack(pady=5)
    crear_boton(frame, "Volver", ventana.destroy, estilo="secundario", ancho=25).pack(pady=12)
