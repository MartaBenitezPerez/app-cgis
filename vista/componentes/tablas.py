import tkinter as tk
from tkinter import ttk

class TablaClinica(ttk.Treeview):
    """Componente Treeview configurado según requerimientos DRY y encapsulación de IDs."""
    def __init__(self, parent, columnas, cabeceras, ocultar_id=False):
        super().__init__(parent, columns=columnas, show="headings")
        
        for col, cab in zip(columnas, cabeceras):
            self.heading(col, text=cab)
            self.column(col, anchor="center", width=150)
            
        if ocultar_id and len(columnas) > 0:
            # Encapsula el ID de forma oculta en la última posición para evitar errores visuales
            ultima_col = f"#{len(columnas)}"
            self.column(ultima_col, width=0, minwidth=0, stretch=tk.NO)
            
        self.pack(fill="both", expand=True, padx=12, pady=5)