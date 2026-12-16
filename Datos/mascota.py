from Datos.medicamentos import medicamentos

class Mascota:
    def __init__(self,nombre,raza,tipo,color,sexo,peso,fecha_Nacimiento,observacion,id_propietario,n_microchip,vacunas) :
        self.__nombre =nombre
        self.__raza =raza
        self.__tipo =tipo
        self.__color =color
        self.__sexo =sexo
        self.__peso =peso
        self.__fecha_Nacimiento =fecha_Nacimiento
        self.__observacion =observacion
        self.__id_propietario =id_propietario
        self.__n_microchip =n_microchip
        self.__vacunas  = vacunas
        self.__medicamentos_recetados = []
        
    def getid_propietario(self):
        return self.__id_propietario

    def getnombre(self):
        return self.__nombre
    
    def getcolor(self):
        return self.__color
    
    def getpeso(self):
        return self.__peso
    
    def getobservacion(self):
        return self.__observacion
    
    def getn_microchip(self):
        return self.__n_microchip
    
    def getraza(self):
        return self.__raza
    
    def getsexo(self):
        return self.__sexo
    
    def getfecha_Nacimiento(self):
        return self.__fecha_Nacimiento
    
    def gettipo(self):
        return self.__tipo
    
    def getvacunas(self):
        return self.__vacunas
    
    def agregar_medicamentos(self, nombre, cantidad, marca):
        medicamento = medicamentos(nombre, cantidad, marca)  
        self.__medicamentos_recetados.append(medicamento)

    def get_medicamentos_recetados(self):
        return self.__medicamentos_recetados
    
    
    
