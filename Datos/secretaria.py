class Secretaria :
    def __init__(self,nombre,id,telefono,mail , contraseña) :
        self.__nombre =  nombre
        self.__id = id
        self.__telefono = telefono
        self.__mail = mail
        self.__contraseña = contraseña
        
    def getnombre(self):
        return self.__nombre
    def getid(self):
        return self.__id
    def gettelefono(self):
        return self.__telefono
    def getmail(self):
        return self.__mail
    def getcontraseña(self):
        return self.__contraseña
    
    
       
limite_inscripciones = 200

inscripciones_realizadas = 0

def realizar_inscripcion():
    global inscripciones_realizadas
    if inscripciones_realizadas < limite_inscripciones:
        inscripciones_realizadas += 1
        print("Inscripción exitosa.")
    else:
        print("Se ha alcanzado el límite de inscripciones. No es posible inscribirse más.")

    
    
