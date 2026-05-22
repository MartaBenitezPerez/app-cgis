import tkinter as tk
from tkinter import messagebox, ttk
from esquemas.tensiones import TensionEsquema
from vista.componentes import CabeceraSeccion, TablaClinica, BarraHerramientas


class VistaEnfermeros(tk.Frame):
    def __init__(self, parent, controlador):
        super().__init__(parent, bg="#f4f7f6")
        self.ctrl = controlador
        self.dibujar_interfaz()

    def dibujar_interfaz(self):
        CabeceraSeccion(self, "Exámenes de Presión Pendientes (Enfermería)")
        
        self.tabla = TablaClinica(
            self, 
            columnas=("nom_p", "fecha", "servicio", "id_l"), 
            cabeceras=("PACIENTE", "PLANIFICADO", "EXAMEN", "ID_LISTA"),
            ocultar_id=True
        )
        
        bh = BarraHerramientas(self)
        bh.añadir_boton("🩺 Ejecutar Examen Clínico", self.abrir_formulario_toma, "BotonVerde.TButton", 0, 0)
        bh.añadir_boton("❌ Incomparecencia / Anular", self.anular, "BotonRojo.TButton", 0, 1)

        self.refrescar_pruebas()

    def refrescar_pruebas(self):
        mapa = self.ctrl.obtener_mapa_pacientes()
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        for p in self.ctrl.obtener_pruebas_pendientes():
            self.tabla.insert("", "end", iid=str(p["_id"]), values=(mapa.get(p["idPaciente"], p["idPaciente"]), p["fecha_prevista"].strftime("%d/%m/%Y %H:%M"), p["servicio"], str(p["_id"])))

    def abrir_formulario_toma(self):
        sel = self.tabla.focus()
        if not sel:
            return messagebox.showwarning("Aviso", "Seleccione un paciente de la cola")
            
        valores = self.tabla.item(sel)['values']
        id_lista, id_p = valores[3], self.ctrl.obtener_id_por_nombre(valores[0])

        from vista.componentes.formularios import VentanaEmergenteBase
        vt = VentanaEmergenteBase(self, "Toma de Tensión", "340x380")
        
        e_s = vt.crear_campo("Sistólica (mmHg):")
        e_d = vt.crear_campo("Diastólica (mmHg):")
        e_m = vt.crear_campo("Método (LOINC):")
        e_v = vt.crear_campo("Valoración Clínico-Textual:")

        def procesar():
            try:
                sis, dia = int(e_s.get()), int(e_d.get())
                toma = TensionEsquema(idPaciente=id_p, sistolica=sis, diastolica=dia, metodo=e_m.get(), valoracion=e_v.get(), valorEnRango=(sis < 140 and dia < 90))
                self.ctrl.registrar_toma_tension(id_lista, toma)
                vt.destroy()
                self.refrescar_pruebas()
                messagebox.showinfo("Éxito", "Toma registrada e inyectada.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                
        ttk.Button(vt, text="✔ Finalizar Toma", style="BotonVerde.TButton", command=procesar).pack(pady=15)

    def anular(self):
        sel = self.tabla.focus()
        if sel and messagebox.askyesno("Anular", "¿Registrar incomparecencia?"):
            self.ctrl.anular_cita(self.tabla.item(sel)['values'][3])
            self.refrescar_pruebas()