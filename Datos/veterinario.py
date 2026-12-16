from Datos.mascota import Mascota

class Veterinario:
    veterinarios_lista = []
    def __init__(self, nombre, especializacion, matricula):
        self.nombre = nombre
        self.especializacion = especializacion
        self.matricula = matricula
        Veterinario.veterinarios_lista.append(self)

    def getnombre(self):
        return self.nombre
    def getmatricula(self):
        return self.matricula
    def getespecializacion(self):
        return self.especializacion
    
    def recetar_medicamentos(self, mascota, nombre, cantidad, marca):
        mascota.agregar_medicamentos(nombre, cantidad, marca)

def agregarVeterinario(lista, nombre, especializacion, matricula):
    nuevoVeterinario = {"nombre": nombre, "especializacion": especializacion, "matricula": matricula}
    lista.append(nuevoVeterinario)


