import re
from datetime import datetime

def validar_dni(dni):
    if dni and dni.isdigit() and len(dni) == 8:
        return True
    else:
        return False

def validar_turnos(id_mascota, doctor, fecha, hora, estado):
    if not id_mascota or not doctor or not fecha or not hora or not estado:
        return False
    else:
        return True
    
def validar_cirugia(id_mascota, id_veterinario, tipo_operacion):
    if not id_mascota or not id_veterinario or not tipo_operacion:
        return False
    else:
        return True

def validar_calendario(fecha,hora_cita,motivo,id_mascota):
    if not fecha or not hora_cita or not motivo or not id_mascota:
        return False
    else:
        return True
    
def validar_guarderia(id_mascota, fecha_reserva, motivo):
    if not id_mascota or not fecha_reserva or not motivo:
        return False
    else:
        return True
    
def validar_internacion(fecha, motivo, id_mascota):
    if not id_mascota or not fecha or not motivo:
        return False
    try:
        fecha_ingresada = datetime.strptime(fecha, "%Y-%m-%d")
        fecha_actual = datetime.now()

        if fecha_ingresada < fecha_actual:
            return False
    except ValueError:
        return False

    return True

def validarCrearTurno(paciente,doctor,fecha,hora,estado):
    if not paciente or not doctor or not fecha or not hora or not estado:
        return False
    else:
        return True

def existe_registro(self, dni):
    self.cursor.execute("SELECT COUNT(*) FROM propietario_mascota WHERE dni = ?", (dni,))
    count = self.cursor.fetchone()[0]
    return count > 0

def validar_telefono(telefono):
    return telefono.isdigit() and len(telefono) == 10


def validar_contraseña(contraseña):
    if len(contraseña) < 8:
        return False

    if not any(c.isupper() for c in contraseña) or \
       not any(c.islower() for c in contraseña) or \
       not any(c.isdigit() for c in contraseña) or \
       not any(c in "!@#$%^&*()_+-=[]{}|;:'\"<>,.?/~" for c in contraseña):
        return False

    if re.search(r'\b(nombre|apellido|fecha|dni)\b', contraseña, re.IGNORECASE):
        return False
    return True
