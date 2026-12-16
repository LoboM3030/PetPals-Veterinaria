class Direccion:
    def __init__(self,id_codigo_Veterinaria,pais,provincia,municipio,ciudad,cod_postal) :
        self.__id_codigo_Veterinaria = id_codigo_Veterinaria
        self.__pais = pais
        self.__provincia = provincia
        self.__municipio = municipio
        self.__ciudad = ciudad
        self.__cod_postal = cod_postal
        
    def getid_codigo_Veterinaria(self):
        return self.__id_codigo_Veterinaria
    def getpais(self):
        return self.__pais
    def getprovincia(self):
        return self.__provincia
    def getmunicipio(self):
        return self.__municipio
    def getciudad(self):
        return self.__ciudad
    def getcod_postal(self):
        return self.__cod_postal