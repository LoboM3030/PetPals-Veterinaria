class Historia_clinica:
    def __init__(self,Id_historiaClinica,Nombre_propietario,Sexo,Edad,Fecha_creacion,Diagnostico,Peso,Tratamientos,cirugias_procedimientos,Numero_de_microchip) :
        self.__Id_historiaClinica = Id_historiaClinica
        self.__Nombre_propietario = Nombre_propietario
        self.__Sexo = Sexo
        self.__Edad = Edad
        self.__Fecha_creacion = Fecha_creacion
        self.__Diagnostico = Diagnostico
        self.__Peso = Peso
        self.__Tratamientos = Tratamientos
        self.__cirugias_procedimientos = cirugias_procedimientos
        self.__Numero_de_microchip = Numero_de_microchip
        
    def getId_historiaClinica(self):
        return self.__Id_historiaClinica
    def getNombre_propietario(self):
        return self.__Nombre_propietario
    def getSexo(self):
        return self.__Sexo
    def getEdad(self):
        return self.__Edad
    def getFecha_creacion(self):
        return self.__Fecha_creacion
    def getDiagnostico(self):
        return self.__Diagnostico
    def getPeso(self):
        return self.__Peso
    def getTratamientos(self):
        return self.__Tratamientos
    def getcirugias_procedimientos(self):
        return self.__cirugias_procedimientos
    def getNumero_de_microchip(self):
        return self.__Numero_de_microchip