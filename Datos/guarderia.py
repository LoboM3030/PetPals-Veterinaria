class GuarderiaMascotas:
    def __init__(self, capacidad_maxima):
        self.capacidad_maxima = capacidad_maxima
        self.ocupados = 0

    def verificar_disponibilidad(self):
        return self.capacidad_maxima - self.ocupados

    def reservar_lugar(self, cantidad):
        if cantidad > 0:
            espacio_disponible = self.verificar_disponibilidad()
            if cantidad <= espacio_disponible:
                self.ocupados += cantidad
                return f"Reserva exitosa para {cantidad} mascotas."
            else:
                return f"No hay suficiente espacio para {cantidad} mascotas. Espacio disponible: {espacio_disponible}"
        else:
            return "La cantidad debe ser mayor que cero."

    def cancelar_reserva(self, cantidad):
        if cantidad > 0 and cantidad <= self.ocupados:
            self.ocupados -= cantidad
            return f"Se cancelaron las reservas de {cantidad} mascotas."
        else:
            return "No se pudo cancelar la reserva. Cantidad no válida."

guarderia = GuarderiaMascotas(10)

