import tkinter as tk
from tkinter import ttk

class Componentes:
    @staticmethod
    def tabla_pacientes(frame):
        columnas = ("nombre", "genero", "fecha", "id_p")
        tabla = ttk.Treeview(frame, columns=columnas, show="headings")
        tabla.heading("nombre", text="Nombre"); tabla.heading("genero", text="Género")
        tabla.heading("fecha", text="Nacimiento")
        tabla.column("id_p", width=0, stretch=tk.NO) 
        tabla.pack(fill="both", expand=True)
        return tabla

    @staticmethod
    def tabla_tensiones(frame):
        columnas = ("sis", "dia", "met", "fec", "val")
        tabla = ttk.Treeview(frame, columns=columnas, show="headings")
        for c in columnas: tabla.heading(c, text=c.upper())
        tabla.pack(fill="both", expand=True)
        return tabla