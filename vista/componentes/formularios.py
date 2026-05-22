import tkinter as tk
from tkinter import ttk, messagebox
from esquemas.pacientes import PacienteEsquema

class VentanaEmergenteBase(tk.Toplevel):
    """Abstracción KISS para la creación de diálogos flotantes."""
    def __init__(self, parent, titulo, dimensiones):
        super().__init__(parent)
        self.title(titulo)
        self.geometry(dimensiones)
        self.resizable(False, False)
        self.grab_set()
        
    def crear_campo(self, etiqueta, predeterminado=""):
        tk.Label(self, text=etiqueta, font=("Segoe UI", 9)).pack(pady=2)
        entry = ttk.Entry(self, width=32)
        if predeterminado:
            entry.insert(0, predeterminado)
        entry.pack(pady=2)
        return entry

    def crear_desplegable_genero(self, etiqueta, predeterminado=""):
        """NUEVO: Crea un combobox con opciones fijas en español para evitar errores."""
        tk.Label(self, text=etiqueta, font=("Segoe UI", 9)).pack(pady=2)
        combo = ttk.Combobox(self, width=30, values=["masculino", "femenino", "otro"], state="readonly")
        
        # Mapeo inverso opcional si viene editado desde la base de datos (FHIR -> Español)
        if predeterminado:
            mapeo_inv = {"male": "masculino", "female": "femenino", "other": "otro", "masculino": "masculino", "femenino": "femenino", "otro": "otro"}
            combo.set(mapeo_inv.get(predeterminado.lower(), "otro"))
        else:
            combo.current(0) # Por defecto selecciona "masculino"
            
        combo.pack(pady=2)
        return combo

class FormularioEmergente:
    # Diccionario global para traducir de forma limpia la interfaz al esquema FHIR requerido
    MAPEO_GENERO = {
        "masculino": "male",
        "femenino": "female",
        "otro": "other"
    }

    @staticmethod
    def alta_paciente(parent, ctrl, on_success):
        v = VentanaEmergenteBase(parent, "CRUD - Alta de Paciente", "360x420")
        tk.Label(v, text="REGISTRO DE EXPEDIENTE", font=("Segoe UI", 11, "bold")).pack(pady=10)
        
        e_n = v.crear_campo("Nombre:")
        e_a = v.crear_campo("Apellidos:")
        # MODIFICADO: Ahora es un desplegable cerrado
        e_g = v.crear_desplegable_genero("Género:")
        e_f = v.crear_campo("Fecha de Nacimiento (YYYY-MM-DD):")

        def guardar():
            try:
                id_generado = f"pac{str(len(ctrl.listar_pacientes())+1).zfill(4)}"
                
                # Traducimos la selección en español al formato esperado por el validador FHIR ('male', 'female', 'other')
                genero_fhir = FormularioEmergente.MAPEO_GENERO.get(e_g.get(), "other")
                
                obj = PacienteEsquema(
                    id=id_generado, 
                    nombre=e_n.get().strip(), 
                    apellidos=e_a.get().strip(), 
                    genero=genero_fhir, 
                    fechaNacimiento=e_f.get().strip()
                )
                
                ctrl.dar_alta_paciente(obj)
                v.destroy()
                on_success()
                messagebox.showinfo("Éxito", "Paciente registrado correctamente en el sistema.")
            except Exception as e:
                messagebox.showerror("Error de Validación", f"Verifique los campos requeridos:\n\n{str(e)}")
                
        ttk.Button(v, text="GUARDAR PACIENTE", style="BotonVerde.TButton", command=guardar).pack(pady=15)

    @staticmethod
    def modificar_paciente(parent, ctrl, id_mongo, valores, on_success):
        v = VentanaEmergenteBase(parent, "CRUD - Editar Paciente", "360x420")
        tk.Label(v, text="CORRECCIÓN DE DATOS", font=("Segoe UI", 11, "bold")).pack(pady=10)
        
        nombre_inicial = valores[0]
        genero_inicial = valores[1]
        fecha_inicial = valores[2]
        
        e_n = v.crear_campo("Nombre:", nombre_inicial)
        e_a = v.crear_campo("Apellidos:", "") 
        # MODIFICADO: También aseguramos el desplegable controlado en la edición
        e_g = v.crear_desplegable_genero("Género:", genero_inicial)
        e_f = v.crear_campo("Fecha de Nacimiento:", fecha_inicial)

        def actualizar():
            try:
                genero_fhir = FormularioEmergente.MAPEO_GENERO.get(e_g.get(), "other")
                
                obj = PacienteEsquema(
                    id=valores[3], 
                    nombre=e_n.get().strip(), 
                    apellidos=e_a.get().strip(), 
                    genero=genero_fhir, 
                    fechaNacimiento=e_f.get().strip()
                )
                ctrl.modificar_paciente(id_mongo, obj)
                v.destroy()
                on_success()
                messagebox.showinfo("Éxito", "Datos del paciente actualizados con éxito.")
            except Exception as e:
                messagebox.showerror("Error de Validación", f"No se pudo actualizar:\n\n{str(e)}")
                
        ttk.Button(v, text="APLICAR CAMBIOS", style="BotonVerde.TButton", command=actualizar).pack(pady=15)