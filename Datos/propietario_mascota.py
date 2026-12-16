class propietario_mascota :
    def __init__(self , nombre,apellido, direccion,telefono, mail, id_propietario,contraseña) :
        self.__nombre = nombre
        self.__apellido = apellido
        self.__direccion = direccion
        self.__telefono = telefono
        self.__mail =mail
        self.__id_propietario = id_propietario
        self.__contraseña = contraseña
        
    def getnombre(self):
        return self.__nombre   
    
    def getapellido(self):
        return self.__apellido
    
    def getdireccion(self):
        return self.__direccion
    
    def gettelefono(self):
        return self.__telefono
    
    def getmail(self):
        return self.__mail  
    
    def getid_propietario(self):
        return self.__id_propietario
    
    def getcontraseña(self):
        return self.__contraseña

    
    
    
        