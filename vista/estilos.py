import tkinter as tk
from tkinter import ttk

class EstilosClinica:
    @staticmethod
    def aplicar():
        style = ttk.Style()
        style.theme_use("clam")
        
        # --- Configuración del Notebook (Pestañas principales) ---
        style.configure("TNotebook", background="#eef2f5", padding=5)
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[15, 6], background="#d1d8e0", foreground="#4b6584")
        style.map("TNotebook.Tab", background=[("selected", "#ffffff")], foreground=[("selected", "#2c3e50")])
        
        # --- Configuración General de Botones Estándar ---
        style.configure("TButton", font=("Segoe UI", 9, "bold"), padding=[10, 5], background="#d1d8e0", foreground="#2c3e50")
        style.map("TButton", background=[("active", "#b2bec3")])
        
        # --- Botón de Confirmación / Altas (Verde) ---
        style.configure("BotonVerde.TButton", font=("Segoe UI", 9, "bold"), background="#2ecc71", foreground="white")
        style.map("BotonVerde.TButton", background=[("active", "#27ae60")])
        
        # --- Botón de Eliminación / Cancelar (Rojo) ---
        style.configure("BotonRojo.TButton", font=("Segoe UI", 9, "bold"), background="#e74c3c", foreground="white")
        style.map("BotonRojo.TButton", background=[("active", "#c0392b")])
        
        # --- Configuración de las Tablas (Treeview) ---
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=28, background="#ffffff", fieldbackground="#ffffff", foreground="#2c3e50")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#2c3e50", foreground="white", padding=5)
        style.map("Treeview", background=[("selected", "#3498db")], foreground=[("selected", "white")])