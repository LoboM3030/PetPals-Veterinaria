class Cirugia:
    def __init__(self,tipo_animal,fecha,veterinario,anestesista,nombre_mascota,nombre_propietario,diagnostico) :
        self.__tipo_animal = tipo_animal
        self.__fecha = fecha
        self.__veterinario = veterinario
        self.__anestesista = anestesista
        self.__nombre_mascota = nombre_mascota
        self.__nombre_propietario = nombre_propietario
        self.__diagnostico =diagnostico
            
    def gettipo_animal(self):
            return self.__tipo_animal
    def getfecha(self):
        return self.__fecha
    def getveterinario(self):
        return self.__veterinario
    def getanestesista(self):
        return self.__anestesista
    def getnombre_mascota(self):
        return self.__nombre_mascota
    def getnombre_propietario(self):
        return self.__nombre_propietario
    def getdiagnostico(self):
        return self.__diagnostico
    
    