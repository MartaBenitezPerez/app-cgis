import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dependencias.database import ClientDatabase
from modelo.consultas_db import ConsultasDB
from controlador.administracion import ControladorAdministracion
from vista.app import AplicacionClinica

def main():
    # Inyección limpia de dependencias (Bajo acoplamiento)
    db_client = ClientDatabase()
    modelo = ConsultasDB(db_client)
    controlador = ControladorAdministracion(modelo)
    
    app = AplicacionClinica(controlador)
    app.iniciar()

if __name__ == "__main__":
    main()