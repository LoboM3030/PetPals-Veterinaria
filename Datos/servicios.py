class Servicios:
    def __init__(self,id_servicio,nombre,motivo,precio,tipo):
        self.__id_servicio = id_servicio
        self.__nombre = nombre
        self.__motivo = motivo
        self.__precio = precio
        self.__tipo = tipo

    def getid_servicio(self):
        return self.__id_servicio
    def getnombre(self):
        return self.__nombre
    def getmotivo(self):
        return self.__motivo
    def getprecio(self):
        return self.__precio
    def gettipo(self):
        return self.__tipo
    