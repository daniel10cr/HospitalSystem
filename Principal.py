# ==========================
# Programa principal
# ==========================

# Crear objetos
paciente = Paciente("Ana López", "5551234567")
medico = Medico("Dr. Carlos Pérez", "Cardiología")
consulta = Consulta(1, paciente.nombre_paciente, medico.nombre_medico)
medicamento = MedicamentoConsulta(1, "Paracetamol", "500 mg")

# Mostrar información
paciente.mostrarInformacion()
print()

medico.mostrarInformacion()
print()

consulta.mostrarInformacion()
print()

medicamento.mostrarInformacion()
print()

# Uso de algunos métodos
paciente.registrarConsulta()
medico.atenderConsulta()
medico.recetarMedicamento()