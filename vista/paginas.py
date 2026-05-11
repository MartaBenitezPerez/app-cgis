import tkinter as tk
from tkinter import messagebox
import uuid
from esquemas.pacientes_esquema import PacienteAltaEsquema, PacienteBajaEsquema
from esquemas.tensiones_esquema import TensionAltaEsquema, TensionBajaEsquema
from modelo.consulta import Consulta
from controlador.altas import GestorAltas
from controlador.bajas import GestorBajas
from vista.componentes import Componentes

class Paginas:
    def __init__(self, root):
        self.root = root
        self.modelo = Consulta()
        self.altas = GestorAltas(self.modelo)
        self.bajas = GestorBajas(self.modelo)
        self.frame = tk.Frame(root); self.frame.pack(fill="both", expand=True)
        self.mostrar_pacientes()

    def mostrar_pacientes(self):
        for w in self.frame.winfo_children(): w.destroy()
        self.tabla = Componentes.tabla_pacientes(self.frame)
        for p in self.modelo.obtener_pacientes():
            self.tabla.insert("", "end", iid=str(p["_id"]), values=(p.get("nombre"), p.get("género"), p.get("fechaNacimiento"), p.get("id")))
        
        self.tabla.bind("<Double-1>", self.abrir_tensiones)
        tk.Button(self.frame, text="Alta", command=self.ventana_alta).pack(side="left")
        tk.Button(self.frame, text="Baja", command=self.ejecutar_baja).pack(side="left")

    def ventana_alta(self):
        v = tk.Toplevel(self.root)
        tk.Label(v, text="Nombre:").pack(); e_n = tk.Entry(v); e_n.pack()
        tk.Label(v, text="Género:").pack(); e_g = tk.Entry(v); e_g.pack()
        tk.Label(v, text="Fecha:").pack(); e_f = tk.Entry(v); e_f.pack()

        def guardar():
            try:
                datos = PacienteAltaEsquema(id=f"pac_{uuid.uuid4().hex[:4]}", nombre=e_n.get(), género=e_g.get(), fechaNacimiento=e_f.get())
                self.altas.guardar_paciente(datos)
                v.destroy(); self.mostrar_pacientes()
            except Exception as e: messagebox.showerror("Error", str(e))
        tk.Button(v, text="Guardar", command=guardar).pack()

    def ejecutar_baja(self):
        sel = self.tabla.selection()
        if sel and messagebox.askyesno("Confirmar", "Borrar?"):
            try:
                datos = PacienteBajaEsquema(id_mongo=sel[0], id_custom=self.tabla.item(sel[0])['values'][3])
                self.bajas.eliminar_paciente_completo(datos)
                self.mostrar_pacientes()
            except Exception as e: messagebox.showerror("Error", str(e))

    def abrir_tensiones(self, event):
        item = self.tabla.focus(); id_c = self.tabla.item(item)['values'][3]
        vt = tk.Toplevel(self.root); tabla_t = Componentes.tabla_tensiones(vt)
        
        def refrescar():
            for i in tabla_t.get_children(): tabla_t.delete(i)
            for t in self.modelo.obtener_tensiones(id_c):
                tabla_t.insert("", "end", iid=str(t["_id"]), values=(t.get("sistolica"), t.get("diastolica"), t.get("metodo"), t.get("fecha"), t.get("valoracion")))
        
        refrescar()
        
        def alta_t():
            try:
                d = TensionAltaEsquema(idPaciente=id_c, sistolica=120, diastolica=80)
                self.altas.guardar_tension(d); refrescar()
            except Exception as e: messagebox.showerror("Error", str(e))
            
        def baja_t():
            s = tabla_t.selection()
            if s:
                try:
                    d = TensionBajaEsquema(id_tension_mongo=s[0])
                    self.bajas.eliminar_medicion_tension(d); refrescar()
                except Exception as e: messagebox.showerror("Error", str(e))

        tk.Button(vt, text="Añadir", command=alta_t).pack()
        tk.Button(vt, text="Borrar", command=baja_t).pack()