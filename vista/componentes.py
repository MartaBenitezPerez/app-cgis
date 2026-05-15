import tkinter as tk
from tkinter import ttk

class Componentes:
    @staticmethod
    def aplicar_estilo():
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estilo de tablas
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=35)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#1e90ff", foreground="white")
        style.map("Treeview", background=[('selected', '#d1e8ff')], foreground=[('selected', '#000000')])
        
        # Estilo de botones
        style.configure("BotonAñadir.TButton", font=("Segoe UI", 10, "bold"), background="#27ae60", foreground="white")
        style.configure("BotonBorrar.TButton", font=("Segoe UI", 10, "bold"), background="#e74c3c", foreground="white")

    @staticmethod
    def crear_tabla(frame, columnas, cabeceras):
        t = ttk.Treeview(frame, columns=columnas, show="headings")
        for col, cab in zip(columnas, cabeceras):
            t.heading(col, text=cab)
            t.column(col, anchor="center", width=150)
        
        # Ocultamos la columna ID si existe
        if "id_c" in columnas:
            t.column("id_c", width=0, stretch=tk.NO)
            
        t.pack(fill="both", expand=True, padx=20, pady=20)
        return t