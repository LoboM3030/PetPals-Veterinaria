import random
import datetime

class Baño:
    def __init__(self, nombre_mascota, especie, estado, descripcionServicio, disponibilidad):
        self.__nombre_mascota = nombre_mascota
        self.__especie = especie
        self.__estado = estado
        self.__descripcionServicio = descripcionServicio
        self.__disponibilidad = disponibilidad
        self.__dia_asignado = None
        self.__fecha_asignada = None

    
    def getnombre_mascota(self):
        return self.__nombre_mascota
    def getEspecie(self):
        return self.__especie
    def getEstado(self):
        return self.__estado
    def getdescripcionServicio(self):
        return self.__descripcionServicio
    def getdisponibilidad(self):
        return self.__disponibilidad
    def getdia_asignado(self):
        return self.__dia_asignado
    def getfecha_asignada(self):
        return self.__fecha_asignada
    
    
    def asignar_turno_aleatorio(self):
        dias_semana = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
        dia_asignado = random.choice(dias_semana)
        
        today = datetime.date.today()
        end_date = today + datetime.timedelta(days=30)
        fecha_asignada = random.choice([str(today + datetime.timedelta(days=i)) for i in range((end_date - today).days)])
        
        self.__dia_asignado = dia_asignado
        self.__fecha_asignada = fecha_asignada

    def obtener_turno_asignado(self):
        return self.__dia_asignado, self.__fecha_asignada
