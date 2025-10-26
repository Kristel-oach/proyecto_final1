from diseño.estilos import (
    configurar_ventana, 
    crear_titulo, 
    crear_boton, 
    crear_frame,
)
import tkinter as tk

from algoritmos.inventario_control import abrir_inventario
from algoritmos.clientes_control import abrir_clientes
from algoritmos.ventas_control import abrir_ventas
from algoritmos.reportes_control import abrir_reportes
from matematica_discreta.matematica_discreta import abrir_matematica_discreta
from algebra_lineal.algebra_lineal import abrir_algebra_lineal


def abrir_menu_ventas():
    ventana = tk.Tk()
    configurar_ventana(ventana, "Menú Principal - Proyecto Final", "480x420")

    ventana.configure(bg="#D2DFE7")

    titulo = tk.Label(
        ventana,
        text="Seleccione el curso / proyecto",
        font=("Arial", 16, "bold"),
        bg="#D2DFE7",   
        fg="#2E3A59"
    )
    titulo.pack(pady=20)

    frame = crear_frame(ventana, padding=20)
    frame.configure(bg="#D2DFE7")  
    frame.pack(pady=10)

    crear_boton(frame, "Algoritmos", lambda: [ventana.destroy(), abrir_menu_sistema()], ancho=38).pack(pady=8)
    crear_boton(frame, "Matemática Discreta", lambda: abrir_matematica_discreta(ventana), ancho=38).pack(pady=8)
    crear_boton(frame, "Álgebra Lineal", lambda: abrir_algebra_lineal(ventana), ancho=38).pack(pady=8)

    separador = tk.Frame(ventana, bg="#D2DFE7", height=2)
    separador.pack(fill="x", pady=15)

    crear_boton(ventana, "Salir", ventana.destroy, estilo="peligro", ancho=24).pack(pady=10)

    ventana.mainloop()


def abrir_menu_sistema():
    ventana = tk.Tk()
    configurar_ventana(ventana, "Sistema de Ventas - Algoritmos", "480x460")

    ventana.configure(bg="#D2DFE7")

    titulo = tk.Label(
        ventana,
        text="Sistema Transaccional de Ventas",
        font=("Arial", 16, "bold"),
        bg="#D2DFE7",   
        fg="#2E3A59"
    )
    titulo.pack(pady=20)

    frame = crear_frame(ventana, padding=20)
    frame.configure(bg="#D2DFE7")
    frame.pack(pady=10)

    crear_boton(frame, "Control de Inventario", abrir_inventario, ancho=38).pack(pady=8)
    crear_boton(frame, "Control de Clientes", abrir_clientes, ancho=38).pack(pady=8)
    crear_boton(frame, "Control de Ventas", abrir_ventas, ancho=38).pack(pady=8)
    crear_boton(frame, "Reportes", abrir_reportes, ancho=38).pack(pady=8)

    separador = tk.Frame(ventana, bg="#D2DFE7", height=2)
    separador.pack(fill="x", pady=15)

    crear_boton(ventana, "Volver", lambda: [ventana.destroy(), abrir_menu_ventas()], estilo="peligr", ancho=28).pack(pady=10)

    ventana.mainloop()


if __name__ == "__main__":
    abrir_menu_ventas()
