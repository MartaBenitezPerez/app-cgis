import tkinter as tk

class CabeceraSeccion(tk.Label):
    """Componente uniforme para títulos principales dentro de las vistas."""
    def __init__(self, parent, texto, fg_color="#2c3e50"):
        super().__init__(
            parent, 
            text=texto.upper(), 
            font=("Segoe UI", 12, "bold"), 
            bg="#f4f7f6", 
            fg=fg_color
        )
        self.pack(pady=12)