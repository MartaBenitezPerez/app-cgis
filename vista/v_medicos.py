import tkinter as tk
from tkinter import ttk, messagebox
from vista.componentes import CabeceraSeccion, TablaClinica, BarraHerramientas

class VistaMedicos(tk.Frame):
    def __init__(self, parent, controlador, callback_refresh_enfermeros):
        super().__init__(parent, bg="#f4f7f6")
        self.ctrl = controlador
        self.refresh_enfermeros = callback_refresh_enfermeros
        self.dibujar_interfaz()

    def dibujar_interfaz(self):
        CabeceraSeccion(self, "Cola Diaria de Consultas Médicas")
        
        self.tabla = TablaClinica(
            self, 
            columnas=("nom_p", "fecha", "estado", "id_l"), 
            cabeceras=("PACIENTE CITADO", "HORA SOLICITUD", "ESTADO", "ID_LISTA"),
            ocultar_id=True
        )
        
        bh = BarraHerramientas(self)
        bh.añadir_boton("🔍 Abrir Diagnóstico e Historial", self.abrir_consulta_emergente)

    def refrescar_consultas(self):
        mapa = self.ctrl.obtener_mapa_pacientes()
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        for c in self.ctrl.obtener_consultas_pendientes():
            self.tabla.insert("", "end", iid=str(c["_id"]), values=(mapa.get(c["idPaciente"], c["idPaciente"]), c["fecha_prevista"].strftime("%d/%m/%Y %H:%M"), c["estado"], str(c["_id"])))

    def abrir_consulta_emergente(self):
        sel = self.tabla.focus()
        if not sel:
            return messagebox.showwarning("Aviso", "Seleccione un paciente de la cola")
            
        valores_lista = self.tabla.item(sel)['values']
        nombre_p = valores_lista[0]
        id_lista = valores_lista[3]
        id_p = self.ctrl.obtener_id_por_nombre(nombre_p)
        estudio = self.ctrl.obtener_estudio_tensiones(id_p)
        
        from vista.componentes.formularios import VentanaEmergenteBase
        vm = VentanaEmergenteBase(self, f"Consulta - {nombre_p}", "600x520")
        
        f_res = tk.Frame(vm, bg="#eef2f5", pady=8, padx=8)
        f_res.pack(fill="x", padx=15, pady=5)
        tk.Label(f_res, text=f"Media Sistólica: {estudio['media_sis']} mmHg  |  Media Diastólica: {estudio['media_dia']} mmHg", bg="#eef2f5", font=("Segoe UI", 9, "bold")).pack()
        
        t_hist = TablaClinica(vm, ("s", "d", "m", "v"), ("SISTÓLICA", "DIASTÓLICA", "MÉTODO TOMA", "VALORACIÓN"))
        for t in self.ctrl.modelo.buscar_por_filtro("tensiones", {"idPaciente": id_p}):
            t_hist.insert("", "end", values=(t["sistolica"], t["diastolica"], t.get("metodo"), t["valoracion"]))

        f_p = tk.LabelFrame(vm, text=" Pautar Seguimiento Automatizado (Enfermería) ", bg="white", padx=10, pady=5)
        f_p.pack(fill="x", padx=15, pady=5)
        spin = tk.Spinbox(f_p, from_=1, to=10, width=4); spin.grid(row=0, column=0, padx=5)
        
        def pautar(tipo):
            self.ctrl.pautar_seguimiento_recurrente(id_p, tipo, int(spin.get()))
            messagebox.showinfo("Éxito", f"Añadidas {spin.get()} tomas en enfermería.")
            self.refresh_enfermeros()

        ttk.Button(f_p, text="Pauta Diaria", command=lambda: pautar("diaria")).grid(row=0, column=1, padx=4)
        ttk.Button(f_p, text="Pauta Semanal", command=lambda: pautar("semanal")).grid(row=0, column=2, padx=4)

        def terminar():
            self.ctrl.atender_cita(id_lista)
            vm.destroy()
            self.refrescar_consultas()
            
        ttk.Button(vm, text="✔ CONCLUIR ENCUENTRO CLÍNICO", style="BotonVerde.TButton", command=terminar).pack(pady=10)