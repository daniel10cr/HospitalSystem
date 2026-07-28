# ==========================
# Clase Consulta
# ==========================

class Consulta:

    def __init__(self, id_consulta, nombre_paciente, nombre_medico, fecha):
        self.id_consulta = id_consulta
        self.nombre_paciente = nombre_paciente
        self.nombre_medico = nombre_medico
        self.fecha = fecha

    def registrarConsulta(self):
        print(f"Consulta {self.id_consulta} registrada.")

    def asignarMedico(self, medico):
        self.nombre_medico = medico

    def asignarPaciente(self, paciente):
        self.nombre_paciente = paciente

    def registrarFecha(self):
        print(f"Fecha de la consulta: {self.fecha}")

    def mostrarInformacion(self):
        print("=== Consulta ===")
        print(f"ID: {self.id_consulta}")
        print(f"Paciente: {self.nombre_paciente}")
        print(f"Médico: {self.nombre_medico}")