import tkinter as tk
from tkinter import ttk
from vista.estilos import EstilosClinica
from vista.v_administracion import VistaAdministracion
from vista.v_medicos import VistaMedicos
from vista.v_enfermeros import VistaEnfermeros

class AplicacionClinica:
    def __init__(self, ctrl_comun):
        self.root = tk.Tk()
        self.root.title("Clínica Sanitaria Profesional - E1 & E2")
        
        # CORREGIDO: Formato de dimensiones limpio "1100x720"
        self.root.geometry("1100x720")
        
        EstilosClinica.aplicar()
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.v_medicos = VistaMedicos(notebook, ctrl_comun, None)
        self.v_enfermeros = VistaEnfermeros(notebook, ctrl_comun)
        self.v_admin = VistaAdministracion(notebook, ctrl_comun, self.v_medicos.refrescar_consultas, self.v_enfermeros.refrescar_pruebas)
        
        self.v_medicos.refresh_enfermeros = self.v_enfermeros.refrescar_pruebas

        notebook.add(self.v_admin, text="🔑 ADMINISTRACIÓN")
        notebook.add(self.v_medicos, text="🩺 CUADRO MÉDICO")
        notebook.add(self.v_enfermeros, text="💉 ENFERMERÍA")

    def iniciar(self):
        self.root.mainloop()