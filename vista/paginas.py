import tkinter as tk
from tkinter import ttk, messagebox
from modelo.consulta import Consulta
from controlador.altas import GestorAltas
from controlador.bajas import GestorBajas
from vista.componentes import Componentes
from esquemas.pacientes_esquema import PacienteAltaEsquema, PacienteBajaEsquema
from esquemas.tensiones_esquema import TensionAltaEsquema, TensionBajaEsquema

class Paginas:
    def __init__(self, root):
        self.root = root
        self.modelo = Consulta()
        self.altas = GestorAltas(self.modelo)
        self.bajas = GestorBajas(self.modelo)
        
        Componentes.aplicar_estilo()
        self.root.configure(bg="#f4f7f6")
        
        self.main_f = tk.Frame(root, bg="#f4f7f6")
        self.main_f.pack(fill="both", expand=True)
        self.dibujar_dashboard()

    def dibujar_dashboard(self):
        for w in self.main_f.winfo_children(): w.destroy()
        
        tk.Label(self.main_f, text="🏥 SISTEMA DE GESTIÓN CLÍNICA", font=("Segoe UI", 24, "bold"), fg="#2c3e50", bg="#f4f7f6").pack(pady=30)
        
        self.tabla = Componentes.crear_tabla(self.main_f, ("n", "g", "f", "id_c"), ("PACIENTE", "GÉNERO", "NACIMIENTO", "ID"))

        for p in self.modelo.obtener_pacientes():
            f_s = p["fechaNacimiento"].strftime("%d/%m/%Y") if "fechaNacimiento" in p else "N/A"
            self.tabla.insert("", "end", iid=str(p["_id"]), values=(p.get("nombre"), p.get("género", "").upper(), f_s, p.get("id")))

        self.tabla.bind("<Double-1>", self.abrir_ficha)
        
        btns = tk.Frame(self.main_f, bg="#f4f7f6")
        btns.pack(pady=20)
        ttk.Button(btns, text="+ ALTA PACIENTE", style="BotonAñadir.TButton", command=self.ventana_paciente).pack(side="left", padx=15)
        ttk.Button(btns, text="X ELIMINAR SELECCIÓN", style="BotonBorrar.TButton", command=self.ejecutar_baja_p).pack(side="left")

    def ventana_paciente(self):
        v = tk.Toplevel(self.root)
        v.geometry("400x500")
        v.title("Nuevo Registro")
        v.configure(bg="white")
        
        tk.Label(v, text="REGISTRAR PACIENTE", font=("Segoe UI", 16, "bold"), bg="white", fg="#27ae60").pack(pady=30)
        
        tk.Label(v, text="Nombre Completo:", bg="white", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=40)
        e_n = ttk.Entry(v, width=35); e_n.pack(pady=10)
        
        tk.Label(v, text="Género (masculino/femenino/otro):", bg="white", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=40)
        e_g = ttk.Entry(v, width=35); e_g.pack(pady=10)
        
        tk.Label(v, text="Fecha (YYYY-MM-DD):", bg="white", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=40)
        e_f = ttk.Entry(v, width=35); e_f.pack(pady=10)

        def confirmar():
            try:
                id_auto = f"pac{str(len(self.modelo.obtener_pacientes())+1).zfill(4)}"
                obj = PacienteAltaEsquema(id=id_auto, nombre=e_n.get(), género=e_g.get(), fechaNacimiento=e_f.get())
                self.altas.guardar_paciente(obj)
                v.destroy()
                self.dibujar_dashboard()
            except Exception as e:
                messagebox.showerror("Error de Validación", str(e))

        ttk.Button(v, text="GUARDAR PACIENTE", style="BotonAñadir.TButton", command=confirmar).pack(pady=30)

    def abrir_ficha(self, event):
        sel = self.tabla.focus()
        if not sel: return
        id_custom = self.tabla.item(sel)['values'][3]
        nom = self.tabla.item(sel)['values'][0]

        vm = tk.Toplevel(self.root); vm.geometry("1000x800"); vm.configure(bg="#f8f9fc")
        tk.Label(vm, text=f"HISTORIAL: {nom}", font=("Segoe UI", 18, "bold"), fg="#1e90ff", bg="#f8f9fc").pack(pady=15)
        
        # --- BLOQUE SUPERIOR DE ACCIONES ---
        f_top = tk.Frame(vm, bg="#f8f9fc")
        f_top.pack(fill="x", padx=30)

        # Formulario de Registro
        f_add = tk.LabelFrame(f_top, text=" Registrar Nueva Medida ", bg="white", padx=15, pady=15, font=("Segoe UI", 10, "bold"))
        f_add.pack(side="left", fill="x", expand=True, pady=10)

        # Labels actualizados a SISTÓLICA y DIASTÓLICA
        tk.Label(f_add, text="SISTÓLICA", bg="white").grid(row=0, column=0); e_s = ttk.Entry(f_add, width=10); e_s.grid(row=1, column=0, padx=5)
        tk.Label(f_add, text="DIASTÓLICA", bg="white").grid(row=0, column=1); e_d = ttk.Entry(f_add, width=10); e_d.grid(row=1, column=1, padx=5)
        tk.Label(f_add, text="MÉTODO", bg="white").grid(row=0, column=2); e_m = ttk.Entry(f_add, width=15); e_m.grid(row=1, column=2, padx=5)
        tk.Label(f_add, text="VALORACIÓN", bg="white").grid(row=0, column=3); e_v = ttk.Entry(f_add, width=20); e_v.grid(row=1, column=3, padx=5)

        # Tabla (se define antes para que el botón de arriba pueda refrescarla)
        t_t = Componentes.crear_tabla(vm, ("s", "d", "m", "f", "v", "id_c"), ("SIST.", "DIAST.", "MÉTODO", "FECHA", "VALORACIÓN", "ID"))

        def ref():
            for i in t_t.get_children(): t_t.delete(i)
            for t in self.modelo.obtener_tensiones(id_custom):
                t_t.insert("", "end", iid=str(t["_id"]), values=(t["sistolica"], t["diastolica"], t["metodo"], t["fecha"].strftime("%d/%m/%Y"), t["valoracion"], str(t["_id"])))

        def add_medida():
            try:
                obj_t = TensionAltaEsquema(
                    idPaciente=id_custom, sistolica=e_s.get(), diastolica=e_d.get(),
                    metodo=e_m.get(), valoracion=e_v.get(), valorEnRango=True
                )
                self.altas.guardar_tension(obj_t)
                ref()
                e_s.delete(0, tk.END); e_d.delete(0, tk.END); e_m.delete(0, tk.END); e_v.delete(0, tk.END)
            except Exception as e:
                messagebox.showerror("Error", str(e))

        ttk.Button(f_add, text="AÑADIR", style="BotonAñadir.TButton", command=add_medida).grid(row=1, column=4, padx=15)

        # Botón de Borrado también arriba (a la derecha del formulario)
        def borrar_medida():
            items = t_t.selection()
            if items and messagebox.askyesno("Borrar", "¿Eliminar esta medición?"):
                obj_baja_t = TensionBajaEsquema(id_tension_mongo=items[0])
                self.bajas.eliminar_tension(obj_baja_t)
                ref()

        ttk.Button(f_top, text="X BORRAR SELECCIONADA", style="BotonBorrar.TButton", command=borrar_medida).pack(side="right", padx=10, pady=20)

        ref() # Carga inicial de datos

    def ejecutar_baja_p(self):
        sel = self.tabla.selection()
        if sel and messagebox.askyesno("Confirmar", "¿Eliminar paciente definitivamente?"):
            obj_baja = PacienteBajaEsquema(id_mongo=sel[0], id_custom=self.tabla.item(sel[0])['values'][3])
            self.bajas.eliminar_paciente(obj_baja)
            self.dibujar_dashboard()