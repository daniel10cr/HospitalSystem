# ==========================
# Clase Medicamento_Consulta
# ==========================

class MedicamentoConsulta:

    def __init__(self, id_consulta, nombre_medicamento, dosis):
        self.id_consulta = id_consulta
        self.nombre_medicamento = nombre_medicamento
        self.dosis = dosis

    def registrarConsulta(self):
        print(f"Medicamento registrado para la consulta {self.id_consulta}.")

    def registrarMedicamento(self, medicamento):
        self.nombre_medicamento = medicamento

    def actualizarDosis(self, dosis):
        self.dosis = dosis

    def mostrarInformacion(self):
        print("=== Medicamento de la Consulta ===")
        print(f"ID Consulta: {self.id_consulta}")
        print(f"Medicamento: {self.nombre_medicamento}")
        print(f"Dosis: {self.dosis}")