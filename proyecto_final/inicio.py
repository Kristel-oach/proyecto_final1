import tkinter as tk
from diseño.estilos import (
    configurar_ventana, 
    crear_titulo, 
    crear_subtitulo, 
    crear_boton, 
    crear_frame
)
from diseño.colores import COLORES
from menu_ventas import abrir_menu_ventas


def abrir_inicio():
    """Cierra la ventana actual y abre el menú de ventas"""
    ventana_inicio.destroy()
    abrir_menu_ventas()



ventana_inicio = tk.Tk()
configurar_ventana(ventana_inicio, "Bienvenido al Proyecto Final", "450x260")


frame_principal = crear_frame(ventana_inicio, padding=20)
frame_principal.pack(expand=True, fill="both")


titulo = crear_titulo(frame_principal, "Bienvenido a nuestro Proyecto Final")
titulo.pack(pady=10)

subtitulo = crear_subtitulo(frame_principal, "Universidad Mariano Gálvez - Jalapa")
subtitulo.pack(pady=5)


crear_boton(frame_principal, "Entrar", abrir_inicio, estilo="principal", ancho=18).pack(pady=15)
crear_boton(frame_principal, "Salir", ventana_inicio.destroy, estilo="secundario", ancho=18).pack()


ventana_inicio.mainloop()
