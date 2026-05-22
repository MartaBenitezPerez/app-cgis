import tkinter as tk
from tkinter import messagebox, ttk
# Importación unificada desde el paquete de componentes atómicos
from vista.componentes import CabeceraSeccion, TablaClinica, BarraHerramientas, FormularioEmergente

class VistaAdministracion(tk.Frame):
    def __init__(self, parent, controlador, refresh_medicos, refresh_enfermeros):
        super().__init__(parent, bg="#f4f7f6")
        self.ctrl = controlador
        self.refresh_medicos = refresh_medicos
        self.refresh_enfermeros = refresh_enfermeros
        self.dibujar_interfaz()

    def dibujar_interfaz(self):
        # Título de la sección utilizando el componente atómico
        CabeceraSeccion(self, "Panel de Control Sanitario (Administradores)")
        
        # Declaración de la tabla encapsulando el ID de forma oculta en la UI
        self.tabla_p = TablaClinica(
            self, 
            columnas=("n", "g", "f", "id_c"), 
            cabeceras=("NOMBRE COMPLETO", "GÉNERO", "FECHA NACIMIENTO", "ID INTERNO"),
            ocultar_id=True
        )
        
        # Distribución limpia de los botones mediante la Barra de Herramientas reutilizable
        bh = BarraHerramientas(self)
        bh.añadir_boton("➕ Alta Paciente", lambda: FormularioEmergente.alta_paciente(self, self.ctrl, self.refrescar_datos), "BotonVerde.TButton", 0, 0)
        bh.añadir_boton("📝 Modificar Paciente", self.ejecutar_modificar, None, 0, 1)
        bh.añadir_boton("❌ Baja Paciente", self.ejecutar_baja, "BotonRojo.TButton", 0, 2)
        bh.añadir_boton("📊 Ver Tensiones", self.aislar_tensiones, None, 0, 3)
        
        # Botones de flujos y derivaciones en la fila inferior
        bh.añadir_boton("🩺 Derivar a Consulta Médico", lambda: self.agendar("consulta"), None, 1, 0, 2, "ew")
        bh.añadir_boton("💉 Solicitar Toma Enfermería", lambda: self.agendar("enfermeria"), None, 1, 2, 2, "ew")

        self.refrescar_datos()

    def refrescar_datos(self):
        # Limpiar la tabla por completo antes de recargar
        for i in self.tabla_p.get_children():
            self.tabla_p.delete(i)
            
        # Diccionario de traducción visual para que el usuario siempre vea castellano amigable
        traduccion_genero = {
            "female": "femenino",
            "male": "masculino",
            "other": "otro",
            "femenino": "femenino",  # Retrocompatibilidad con datos antiguos de la BD
            "masculino": "masculino",
            "otro": "otro"
        }
            
        # Consultar y renderizar los pacientes desde el controlador
        for p in self.ctrl.listar_pacientes():
            f_s = p["fechaNacimiento"].strftime("%d/%m/%Y") if hasattr(p["fechaNacimiento"], 'strftime') else str(p["fechaNacimiento"])
            
            # Combinación estética dinámica de Nombre y Apellidos para la interfaz
            nombre_completo = f"{p.get('nombre', '')} {p.get('apellidos', '')}".strip()
            
            # SOPORTE HÍBRIDO: Buscamos primero 'genero' (nuevo con Pydantic/FHIR) y si no existe 'género' (antiguo plano)
            genero_raw = p.get("genero") if p.get("genero") is not None else p.get("género", "otro")
            
            # Traducimos el código técnico ('female', 'male', etc.) a string legible en español
            genero_bonito = traduccion_genero.get(str(genero_raw).lower(), "otro")
            
            # Insertamos los datos. El valor 'id' (id_custom) va al final y queda 100% oculto al usuario
            self.tabla_p.insert("", "end", iid=str(p["_id"]), values=(nombre_completo, genero_bonito, f_s, p.get("id")))

    def ejecutar_modificar(self):
        sel = self.tabla_p.selection()
        if not sel:
            return messagebox.showwarning("Aviso", "Seleccione un paciente de la tabla para modificar")
        FormularioEmergente.modificar_paciente(self, self.ctrl, sel[0], self.tabla_p.item(sel[0])['values'], self.refrescar_datos)

    def ejecutar_baja(self):
        sel = self.tabla_p.selection()
        if sel and messagebox.askyesno("Baja", "¿Eliminar permanentemente al paciente y todo su histórico clínico?"):
            self.ctrl.dar_baja_paciente(sel[0], self.tabla_p.item(sel[0])['values'][3])
            self.refrescar_datos()

    def agendar(self, servicio):
        sel = self.tabla_p.selection()
        if not sel:
            return messagebox.showwarning("Aviso", "Seleccione un paciente de la lista para agendar servicio")
        id_custom = self.tabla_p.item(sel[0])['values'][3]
        self.ctrl.registrar_en_lista(id_custom, servicio)
        messagebox.showinfo("Éxito", f"Paciente derivado correctamente a la cola de {servicio.upper()}.")
        self.refresh_medicos() if servicio == "consulta" else self.refresh_enfermeros()

    def aislar_tensiones(self):
        sel = self.tabla_p.selection()
        if not sel:
            return messagebox.showwarning("Aviso", "Seleccione un paciente para consultar su histórico")
        
        valores = self.tabla_p.item(sel[0])['values']
        nombre_paciente = valores[0]
        id_custom_paciente = valores[3]
        
        # Obtener las tomas del paciente específico filtrando por su ID custom
        tomas = self.ctrl.modelo.buscar_por_filtro("tensiones", {"idPaciente": id_custom_paciente})
        
        # Levantamos una ventana emergente limpia e independiente usando la base común
        from vista.componentes.formularios import VentanaEmergenteBase
        v = VentanaEmergenteBase(self, f"Historial - {nombre_paciente}", "600x380")
        CabeceraSeccion(v, f"Tomas Registradas: {nombre_paciente}")
        
        if not tomas:
            tk.Label(v, text="Este paciente no registra ninguna toma de tensión actualmente.", font=("Segoe UI", 10, "italic"), fg="gray").pack(pady=50)
        else:
            # Reutilizamos el componente TablaClinica para pintar las constantes médicas de forma uniforme
            t_view = TablaClinica(v, ("s", "d", "m", "f", "v", "r"), ("SISTÓLICA", "DIASTÓLICA", "MÉTODO TOMA", "FECHA Y HORA", "VALORACIÓN", "EN RANGO"))
            for t in tomas:
                f_t = t["fecha"].strftime("%d/%m/%Y %H:%M") if hasattr(t["fecha"], 'strftime') else str(t["fecha"])
                rango_txt = "SÍ" if t.get("valorEnRango") else "NO"
                t_view.insert("", "end", values=(t.get("sistolica"), t.get("diastolica"), t.get("metodo"), f_t, t.get("valoracion"), rango_txt))
                
        ttk.Button(v, text="CERRAR HISTORIAL", command=v.destroy).pack(pady=12)