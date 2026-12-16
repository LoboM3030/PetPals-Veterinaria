import random
import datetime

class Vacunas:
    def __init__(self,id_vacuna,Id_historiaClinica,Nombre_vacuna,Fecha_administracion, Fecha_repeticion,Estado,observaciones) :
        self.__idvacuna = id_vacuna
        self.__id_historiaClinica = Id_historiaClinica
        self.__Nombre_vacuna = Nombre_vacuna
        self.__Fecha_administracion = Fecha_administracion
        self.__Fecha_repeticion = Fecha_repeticion
        self.__Estado =Estado
        self.__observaciones = observaciones
        
    def getid_vacuna(self):
        return self.__idvacuna
    
    def getId_historiaClinica(self):
        return self.__id_historiaClinica
    
    def getNombre_vacuna(self):
        return self.__Nombre_vacuna
    
    def getFecha_administracion(self):
        return self.__Fecha_administracion
    
    def getFecha_repeticion(self):
        return self.__Fecha_repeticion
    
    def getEstado(self):
        return self.__Estado
    
    def getobservaciones(self):
        return self.__observaciones
