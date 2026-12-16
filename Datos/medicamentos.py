class medicamentos:
    def __init__(self,nombre,cantidad,marca) :
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__marca = marca
        
    def getnombre(self):
        return self.__nombre

    def getcantidad(self):
        return self.__cantidad

    def getmarca(self):
        return self.__marca
        
        
        
        