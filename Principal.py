# ==========================
# Programa principal
# ==========================

# Importamos las clases

from Paciente import Paciente
from Medico import Medico
from Consulta import Consulta
from MedicamentoConsulta import MedicamentoConsulta


# Creamos algunos objetos
paciente = Paciente("Ana López", "5551234567")
medico = Medico("Dr. Carlos Pérez", "Cardiología")
consulta = Consulta(103, paciente.nombre_paciente, medico.nombre_medico,"7/28/26")
medicamento = MedicamentoConsulta(22, "Paracetamol", "500 mg")

# Mostrar información
paciente.mostrarInformacion()
print()

medico.mostrarInformacion()
print()

consulta.mostrarInformacion()
print()

medicamento.mostrarInformacion()
print()

# Uso de algunos métodos para los objetos creados arriba
paciente.registrarConsulta()
consulta.registrarFecha()
medico.atenderConsulta()
medico.recetarMedicamento()