import random
import datetime

class Paseador:
    def __init__(self, id_paseador, nombre, apellido, edad,dni, direccion, telefono):
        self.__id_paseador = id_paseador
        self.__nombre = nombre
        self.__apellido = apellido
        self.__edad = edad
        self.__dni = dni
        self.__direccion = direccion
        self.__telefono = telefono


    def getnombre(self):
        return self.__nombre
    
    def getapellido(self):
        return self.__apellido
    
    def gettelefono(self):
        return self.__telefono
    
    def getid_paseador(self):
        return self.__id_paseador
    
    def getedad(self):
        return self.__edad
    
    def getdni(self):
        return self.__dni
    
    def getid_direccion(self):
        return self.__direccion
    
    def asignar_turno_aleatorio(self):
        dias_semana = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
        dia_asignado = random.choice(dias_semana)

        today = datetime.date.today()
        end_date = today + datetime.timedelta(days=30)
        fecha_asignada = random.choice([str(today + datetime.timedelta(days=i)) for i in range((end_date - today).days)])

        self.__dia_asignado = dia_asignado
        self.__fecha_asignada = fecha_asignada

    def asignar_paseador(self, paseador):
        self.__paseador_asignado = paseador

    def obtener_turno_asignado(self):
        return self.__dia_asignado, self.__fecha_asignada

    def obtener_paseador_asignado(self):
        return self.__paseador_asignado
    
    paseadores = [
    {
        "id_paseador": 1,
        "nombre": "Juan",
        "apellido": "Pérez",
        "edad": 30,
        "dni": "12345678A",
        "direccion": "Calle Principal, 123",
        "telefono": "555-123-456"
    },
    {
        "id_paseador": 2,
        "nombre": "María",
        "apellido": "González",
        "edad": 28,
        "dni": "87654321B",
        "direccion": "Avenida Central, 456",
        "telefono": "555-789-012"
    },
    {
        "id_paseador": 3,
        "nombre": "Carlos",
        "apellido": "López",
        "edad": 35,
        "dni": "23456789C",
        "direccion": "Calle Secundaria, 789",
        "telefono": "555-234-567"
    },
    {
        "id_paseador": 4,
        "nombre": "Laura",
        "apellido": "Martínez",
        "edad": 25,
        "dni": "76543210D",
        "direccion": "Calle Tranquila, 101",
        "telefono": "555-678-901"
    },
    {
        "id_paseador": 5,
        "nombre": "Pedro",
        "apellido": "Sánchez",
        "edad": 32,
        "dni": "34567890E",
        "direccion": "Avenida Norte, 210",
        "telefono": "555-123-987"
    },
    {
        "id_paseador": 6,
        "nombre": "Carmen",
        "apellido": "Rodríguez",
        "edad": 27,
        "dni": "65432109F",
        "direccion": "Calle Este, 321",
        "telefono": "555-234-876"
    },
    {
        "id_paseador": 7,
        "nombre": "Luis",
        "apellido": "Gómez",
        "edad": 29,
        "dni": "43210987G",
        "direccion": "Calle Oeste, 432",
        "telefono": "555-345-765"
    },
    {
        "id_paseador": 8,
        "nombre": "Ana",
        "apellido": "Hernández",
        "edad": 31,
        "dni": "32109876H",
        "direccion": "Avenida Sur, 543",
        "telefono": "555-456-654"
    },
    {
        "id_paseador": 9,
        "nombre": "Javier",
        "apellido": "Fernández",
        "edad": 26,
        "dni": "21098765I",
        "direccion": "Calle Residencial, 654",
        "telefono": "555-567-543"
    },
    {
        "id_paseador": 10,
        "nombre": "Elena",
        "apellido": "Lara",
        "edad": 33,
        "dni": "10987654J",
        "direccion": "Avenida Principal, 987",
        "telefono": "555-678-432"
    }
]

    
    
