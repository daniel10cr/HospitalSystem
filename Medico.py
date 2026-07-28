# ==========================
# Clase Médico
# ==========================

class Medico:

    def __init__(self, nombre_medico, especialidad):
        self.nombre_medico = nombre_medico
        self.especialidad = especialidad

    def registrarNombre(self, nombre):
        self.nombre_medico = nombre

    def atenderConsulta(self):
        print(f"El médico {self.nombre_medico} está atendiendo una consulta.")

    def recetarMedicamento(self):
        print(f"El médico {self.nombre_medico} ha recetado un medicamento.")

    def actualizarEspecialidad(self, especialidad):
        self.especialidad = especialidad

    def mostrarInformacion(self):
        print("=== Médico ===")
        print(f"Nombre: {self.nombre_medico}")
        print(f"Especialidad: {self.especialidad}")