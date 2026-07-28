# ==========================
# Clase Paciente
# ==========================

class Paciente:

    def __init__(self, nombre_paciente, telefono_paciente):
        self.nombre_paciente = nombre_paciente
        self.telefono_paciente = telefono_paciente

    def registrarNombre(self, nombre):
        self.nombre_paciente = nombre

    def registrarTelefono(self, telefono):
        self.telefono_paciente = telefono

    def registrarConsulta(self):
        print(f"Se registró una consulta para {self.nombre_paciente}.")

    def actualizarDatos(self, nombre, telefono):
        self.nombre_paciente = nombre
        self.telefono_paciente = telefono

    def mostrarInformacion(self):
        print("=== Paciente ===")
        print(f"Nombre: {self.nombre_paciente}")
        print(f"Teléfono: {self.telefono_paciente}")