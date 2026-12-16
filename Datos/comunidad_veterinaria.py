class Comunidad_veterinaria:
    def __init__(self) :
        #self.__id_veterinaria = id_veterinaria
        self.citas_programadas = {
               "2023-10-30": ["10:00 AM", "11:00 AM" , "13:00 PM" , "16:00 PM"],
               "2023-10-31": ["09:00 AM", "11:00 AM" , "13:00 PM", "14:00 PM"],
               "2023-11-01": ["09:00 AM", "11:00 AM" , "13:00 PM", "14:00 PM" , "15:00 PM"],
               "2023-11-02": ["09:00 AM", "11:00 AM" , "13:00 PM", "14:00 PM" , "15:00 PM"],
               "2023-11-03": ["09:00 AM", "11:00 AM" , "13:00 PM", "14:00 PM" , "15:00 PM"],
               "2023-11-04": ["09:00 AM", "11:00 AM" , "13:00 PM", "14:00 PM" , "15:00 PM"],
           }

    #def getid_veterinaria(self):
    #    return self.__id_veterinaria
    
    def mostrar_fechas_disponibles(self):
        print("Fechas disponibles:")
        for fecha in self.citas_programadas:
            print(fecha)

    def mostrar_horas_disponibles(self, fecha):
        if fecha in self.citas_programadas:
            horas_ocupadas = self.citas_programadas[fecha]
            todas_las_horas = ["08:00 AM", "09:00 AM", "10:00 AM", "11:00 AM", "12:00 PM", "13:00 PM", "14:00 PM", "15:00 PM"]
            horas_disponibles = [hora for hora in todas_las_horas if hora not in horas_ocupadas]
            print(f"Horas disponibles el dia {fecha}:")
            for hora in horas_disponibles:
                print(hora)
        else:
            print(f"No hay citas programadas para el dia {fecha}")
            