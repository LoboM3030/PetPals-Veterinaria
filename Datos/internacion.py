class Internacion:
    def __init__(self, Observaciones, Duracion,id_historiaClinica) :
        self.__Observaciones = Observaciones
        self.__Duracion = Duracion
        self.__id_historiaClinica = id_historiaClinica
        #cambiar los datos por los correctos
        
    def getObservaciones(self):
        return self.__Observaciones
    def getDuracion(self):
        return self.__Duracion
    def getid_historiaClinica(self):
        return self.__id_historiaClinica
    
    