import tkinter as tk
from tkinter import ttk

class BarraHerramientas(tk.Frame):
    """Contenedor horizontal / rejilla para agrupar comandos operacionales."""
    def __init__(self, parent):
        super().__init__(parent, bg="#f4f7f6")
        self.pack(pady=12)

    def añadir_boton(self, texto, comando, estilo=None, fila=0, columna=0, columnspan=1, sticky=None):
        btn = ttk.Button(self, text=texto.upper(), command=comando)
        if estilo:
            btn.configure(style=estilo)
        btn.grid(row=fila, column=columna, columnspan=columnspan, padx=6, pady=5, sticky=sticky)
        return btn