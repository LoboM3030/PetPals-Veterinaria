class Avisos:
    def __init__(self,motivo,hora,fecha) :
        self.__motivo = motivo
        self.__hora = hora
        self.__fecha = fecha
        
    def getmotivo(self):
        return self.__motivo
    def gethora(self):
        return self.__hora
    def getfecha(self):
        return self.__fecha
    
    def mostrarAviso(motivo,hora,fecha):
        print("Campaña de vacunacion")
        print("")
        
        