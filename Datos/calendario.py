class Calendario :
    def __init__(self , fecha , hora_cita , motivo) :
        self.__fecha = fecha
        self.__hora_cita = hora_cita
        self.__motivo = motivo
        
    def getfecha(self):
        return self.__fecha
    def gethora_cita(self):
        return self.__hora_cita
    def getmotivo(self):
        return self.__motivo
    