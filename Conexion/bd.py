from Validaciones.validaciones import validar_dni
import sqlite3


class Conexion:

    def __init__(self, nombreBD):
        self.nombreBD = nombreBD
        self.conexion = sqlite3.connect(nombreBD)
        self.cursor = self.conexion.cursor()
    
    def crearTablaPropietario(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS propietario_mascota(
        `id_propietario` INTEGER PRIMARY KEY AUTOINCREMENT,
        `nombre` varchar(50) NOT NULL,
        `apellido` varchar(50) NOT NULL,
        `dni` varchar(20) NOT NULL,
        `direccion` varchar(100) DEFAULT NULL,
        `telefono` varchar(15) DEFAULT NULL,
        `mail` varchar(100) DEFAULT NULL,
        `contraseña` int(8) DEFAULT NULL,
        FOREIGN KEY (`id_propietario`) REFERENCES `mascota` (`id_propietario`)
        )
        ''')
        self.conexion.commit()
        
    def crearTablaMascota(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS mascota(
            `id_mascota` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            `nombre` varchar(45) NOT NULL,
            `raza` varchar(30) DEFAULT NULL,
            `tipo` varchar(45) DEFAULT NULL,
            `color` varchar(20) DEFAULT NULL,
            `sexo` char(5) DEFAULT NULL,
            `peso` decimal(5,2) DEFAULT NULL,
            `fecha_Nacimiento` int(11) DEFAULT NULL,
            `observacion` text DEFAULT NULL,
            `id_propietario` INTEGER NOT NULL,
            `n_microchip` varchar(20) DEFAULT NULL,
            FOREIGN KEY (`id_propietario`) REFERENCES `propietario_mascota` (`id_propietario`)
        )
        ''')
        self.conexion.commit()

        
    def crearTablaMedicamentos(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS medicamento(
           `id_medicamento` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
           `id_mascota` INTEGER NOT NULL,
           `nombre` varchar(45) NOT NULL,
           `cantidad` int(11) DEFAULT NULL,
           `marca` varchar(30) DEFAULT NULL,
           FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
         )
        ''')
        self.conexion.commit()
        
    def crearTablaCalendario(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS calendario (
                `fecha` date NOT NULL,
                `hora_cita` time NOT NULL,
                `motivo` text DEFAULT NULL,
                `id_mascota` INTEGER NOT NULL,
                FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
            )
        ''')
        self.conexion.commit()

    
    def crearTablaSecretaria(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS secretaria(
            `id_secretaria` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            `nombre` varchar(255) NOT NULL,
            `telefono` varchar(15) DEFAULT NULL,
            `mail` varchar(255) DEFAULT NULL,
            `contraseña` varchar(45) NOT NULL,
            `dni` int(8) NOT NULL
        )
        ''')
        self.conexion.commit()
        
    def crearTablaVeterinario(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS veterinario(
           `id_veterinario` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
           `nombre` varchar(45) NOT NULL,
           `especializacion` varchar(45) NOT NULL,
           `matricula` varchar(45) NOT NULL,
           `contraseña` varchar(45) NOT NULL,
           `dni` int(8) NOT NULL
        )
        ''')
        self.conexion.commit()
    
    def crearTablaVacunas(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS vacuna(
            `id_vacuna_mascota` INTEGER PRIMARY KEY AUTOINCREMENT,
            `id_mascota` INTEGER,
            `nombre_vacuna` varchar(45) NOT NULL,
            `fecha_administracion` date DEFAULT NULL,
            `observacion` text DEFAULT NULL,
            FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
        )
        ''')
        self.conexion.commit()
        
    def crearTablaCirugias(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS cirugia(
            `id_mascota` int(11) NOT NULL,
            `id_veterinario` int(11) NOT NULL,
            `tipo_operacion` varchar(45) DEFAULT NULL
        )
        ''')
        self.conexion.commit()
        
    def crearTablaDireccion(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS direccion(
            `id_direccion` int(11) NOT NULL,
            `provincia` varchar(45) DEFAULT NULL,
            `veterinaria_id` int(11) DEFAULT NULL
        )
        ''')
        self.conexion.commit()
        
    def crearTablaTurno(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS turnos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_mascota INTEGER NOT NULL,
            doctor TEXT,
            fecha TEXT,
            hora TEXT,
            estado TEXT,
            FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
                )''')
        self.conexion.commit()
    
    def crearTablaHistoria_clinica(self):
         self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS historiaclinica (
                `id_historia_clinica` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                `id_mascota` INTEGER NOT NULL,
                `fecha_atencion` DATE NOT NULL,
                `motivo` TEXT DEFAULT NULL,
                `diagnostico` TEXT DEFAULT NULL,
                `detalle` TEXT DEFAULT NULL,
                FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
            )'''
            )
         self.conexion.commit()
    
    def crearTablaInternacion(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS internacion (
            `id_internacion` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            `fecha` date DEFAULT NULL,
            `motivo` text DEFAULT NULL,
            `duracion` text DEFAULT NULL,
            `estado_solicitud` text DEFAULT NULL,
            `id_mascota` INTEGER,
            FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
                )''')
        self.conexion.commit()
        
    def crearTablaMensaje(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS  mensaje(
            `fecha` date NOT NULL,
            `hora_cita` time NOT NULL,
            `motivo` text DEFAULT NULL
                )''')
        self.conexion.commit()
        
    def crearTablaServicio(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS servicio (
            `id_servicio` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            `nombre_servicio` varchar(45) NOT NULL,
            `id_mascota` INTEGER,
            FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
        )''')
        self.conexion.commit()
        
    def crearTablaVeterinaria(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS  veterinaria_Local(
           `id_veterinaria` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
           `nombre` varchar(45) NOT NULL
                )''')
        self.conexion.commit()
    
    def crearTablaReserva(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS reserva (
            `id_reserva` INTEGER PRIMARY KEY,
            `id_mascota` INTEGER NOT NULL,
            `fecha_reserva` DATE NOT NULL,
            `motivo` varchar(50),
            FOREIGN KEY (`id_mascota`) REFERENCES `mascota` (`id_mascota`)
                )''')
        self.conexion.commit()
        
    def crearTablaStock(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS stock (
            id_veterinaria INTEGER ,
            `id_stock` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            `nombre` varchar(50) NOT NULL,
            `cantidad` INTEGER NOT NULL,
            `categoria` VARCHAR(50) NOT NULL,
            FOREIGN KEY (`id_veterinaria`) REFERENCES `veterinaria` (`id_veterinaria`)
                )''')
        self.conexion.commit()
        
    def crearTablaCampaña(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS campaña (
            id_campaña INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            `nombre` varchar(50) NOT NULL,
            `fecha` date NOT NULL,
            `suministro` VARCHAR(50) NOT NULL,
            `direccion` VARCHAR(50)
                )''')
        self.conexion.commit()
    
    def crearTablaInscriptosAlaCampaña(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS inscriptoAlaCampaña (
            id_campaña INTEGER PRIMARY KEY,
            `nombre_propietario` varchar(50) NOT NULL,
            `nombre_mascota` VARCHAR(50) NOT NULL,
            `telefono` VARCHAR(15),
            FOREIGN KEY (`id_campaña`) REFERENCES `campaña` (`id_campaña`)
                )''')
        self.conexion.commit()
        
    def crearTablaProvincias(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS provincia (
            id_provincia INTEGER PRIMARY KEY,
            nombre_provincia TEXT NOT NULL
                )''')
        self.conexion.commit()
        
    def crearTablaVeterinarias(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS veterinaria (
            id_veterinaria INTEGER PRIMARY KEY,
            nombre_veterinaria TEXT NOT NULL,
            id_provincia INTEGER,
            FOREIGN KEY (id_provincia) REFERENCES provincia (id_provincia)
                )''')
        self.conexion.commit()
        
    def crearTablaProcedimientos(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS procedimiento (
            id_procedimiento INTEGER PRIMARY KEY,
            nombre_procedimiento TEXT NOT NULL,
            id_veterinaria INTEGER,
            FOREIGN KEY (id_veterinaria) REFERENCES veterinaria (id_veterinaria)
                )''')
        self.conexion.commit()
    
    def crearTablaguarderia(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS guarderia (
            id_guarderia INTEGER PRIMARY KEY,
            fecha DATE NOT NULL,
            capacidad_maxima INTEGER NOT NULL,
            mascotas_admitidas INTEGER NOT NULL
                )''')
        self.conexion.commit()
        
    def crearTablahoras_disponibles(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS horas_disponibles (
            fecha DATE NOT NULL,
            hora_cita TIME NOT NULL
                )''')
        self.conexion.commit()
    
    def crearTablaDocumentos_mascota(self):
        self.cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS estudio (
        id_estudio INTEGER PRIMARY KEY AUTOINCREMENT,
        id_mascota INTEGER,
        radiografia BLOB,
        documentos_varios BLOB,
        FOREIGN KEY (id_mascota) REFERENCES mascota (id_mascota)
                )''')
        self.conexion.commit()
        #TABLA NUEVA#
    def crearTablaPerfiles(self):
        self.cursor.execute(''' 
            CREATE TABLE IF NOT EXISTS perfiles (
                id_perfil INTEGER PRIMARY KEY AUTOINCREMENT,
                id_mascota INTEGER,
                id_propietario INTEGER,
                id_veterinario INTEGER,
                id_secretaria INTEGER,
                ruta_imagen_perfil BLOB, 
                FOREIGN KEY (id_mascota) REFERENCES mascota (id_mascota),
                FOREIGN KEY (id_propietario) REFERENCES propietario_mascota (id_propietario),
                FOREIGN KEY (id_veterinario) REFERENCES veterinario (id_veterinario),
                FOREIGN KEY (id_secretaria) REFERENCES secretaria (id_secretaria)
            )''')
        self.conexion.commit()
        
        


    def insertarImagenPerfil(self, id_mascota, id_propietario, id_veterinario, id_secretaria, ruta_imagen_perfil):
        try:
            self.cursor.execute("""
                INSERT INTO perfiles (id_mascota, id_propietario, id_veterinario, id_secretaria, ruta_imagen_perfil)
                VALUES (?, ?, ?, ?, ?)
            """, (id_mascota, id_propietario, id_veterinario, id_secretaria, ruta_imagen_perfil))

            self.conexion.commit()
            return True
        except Exception as e:
            print("Error al insertar imagen en el perfil:", e)
            return False

        
    #def mostrarImagenPerfil(self):
    #    try:
    #        self.cursor.execute("""
    #            SELECT * FROM perfiles
    #        """)
    #        resultados = self.cursor.fetchall()
    #        return resultados
    #    except Exception as e:
    #        print("Error al obtener imagen en el perfil:", e)
    #        return None
        
    def mostrarImagenMascota(self, id_mascota):
        try:
            consulta = """
                SELECT ruta_imagen_perfil FROM perfiles
                WHERE id_mascota = ?
            """
            self.cursor.execute(consulta, (id_mascota,))
            resultado = self.cursor.fetchone()

            if resultado:
                return resultado[0] 
            else:
                return None  
        except Exception as e:
            print("Error al obtener imagen de la mascota:", e)
            return None
    
    
    def obtenerRutaImagenPropietario(self, id_propietario):
        try:
            self.cursor.execute("""
                SELECT ruta_imagen_perfil FROM perfiles
                WHERE id_propietario = ?
            """, (id_propietario,))
            resultado = self.cursor.fetchone()

            if resultado:
                return resultado[0]
            else:
                return None
        except Exception as e:
            print("Error al obtener imagen del propietario:", e)
            return None
        
    def obtenerRutaImagenVeterinario(self, id_veterinario):
        try:
            self.cursor.execute("""
                SELECT ruta_imagen_perfil FROM perfiles
                WHERE id_veterinario = ?
            """, (id_veterinario,))
            resultado = self.cursor.fetchone()

            if resultado:
                return resultado[0]
            else:
                return None
        except Exception as e:
            print("Error al obtener imagen del veterinario:", e)
            return None

    
    def InsertarPropietario(self, nombre, apellido, dni, direccion, telefono, mail, contraseña):
        try:
            self.cursor.execute(
                "INSERT INTO propietario_mascota (`nombre`, `apellido`, `dni`, `direccion`, `telefono`, `mail`, `contraseña`) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (nombre, apellido, dni, direccion, telefono, mail, contraseña)
            )
            self.conexion.commit()
            self.cursor.execute("SELECT last_insert_rowid()")
            id_propietario = self.cursor.fetchone()[0]
            print("Los datos se han registrado con éxito.")
            return id_propietario
        except sqlite3.Error as e:
            print("Error al insertar el propietario:", e)
            return None

    
    def InsertarMascota(self, nombre, raza, tipo, color, sexo, peso, fecha_nacimiento, observacion, n_microchip, id_propietario):
        try:
            self.cursor.execute(
                "INSERT INTO mascota (`nombre`, `raza`, `tipo`, `color`, `sexo`, `peso`, `fecha_Nacimiento`, `observacion`, `n_microchip`, `id_propietario`) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (nombre, raza, tipo, color, sexo, peso, fecha_nacimiento, observacion, n_microchip, id_propietario)
            )
            self.conexion.commit()
            print("La mascota se ha registrado con éxito.")
        except sqlite3.Error as e:
            print("Error al insertar la mascota:", e)

    def ObtenertodasMascota(self):
        self.cursor.execute("SELECT * FROM mascota")
        mascotas = self.cursor.fetchall() 
        return mascotas
    
    def ObtenertodosPropietarios(self):
        self.cursor.execute("SELECT * FROM propietario_mascota")
        propietarios = self.cursor.fetchall() 
        return propietarios

    
    
    def obtener_disponibilidad(self, fecha_reserva):
        self.cursor.execute("SELECT capacidad_maxima, mascotas_admitidas FROM guarderia WHERE fecha = ?", (fecha_reserva,))
        result = self.cursor.fetchone()
        return result if result else (0, 0)


    def ObtenerPropietarioporNombre(self, id_propietario):
        consulta = "SELECT nombre FROM propietario_mascota WHERE id_propietario = ?"
        self.cursor.execute(consulta, (id_propietario,))
        return self.cursor.fetchone()
    
    def ObtenerVeterinarioporNombre(self, id_veterinario):
        try:
            self.cursor.execute("""
                SELECT nombre FROM veterinarios
                WHERE id_veterinario = ?
            """, (id_veterinario,))
            resultado = self.cursor.fetchone()

            if resultado:
                return resultado[0]
            else:
                return None
        except Exception as e:
            print("Error al obtener nombre del veterinario:", e)
            return None

    def ObtenerSecretarioporNombre(self, id_secretario):
        try:
            self.cursor.execute("""
                SELECT nombre FROM secretarios
                WHERE id_secretario = ?
            """, (id_secretario,))
            resultado = self.cursor.fetchone()

            if resultado:
                return resultado[0]
            else:
                return None
        except Exception as e:
            print("Error al obtener nombre del secretario:", e)
            return None
    
    def ObtenerMascota(self, nombre):
        consulta = "SELECT * FROM mascota WHERE nombre = ?"
        self.cursor.execute(consulta, (nombre,))
        return self.cursor.fetchone()
        
    def ObtenerMascota_filtro(self, nombre):
        consulta = "SELECT * FROM mascota WHERE nombre = ?"
        self.cursor.execute(consulta, (nombre,))
        resultado = self.cursor.fetchall()
        return resultado
    
    def ObtenerMascota_filtros(self, nombre ):
        consulta = "SELECT * FROM mascota WHERE nombre = ? "
        self.cursor.execute(consulta, (nombre,))
        resultado = self.cursor.fetchall()
        return resultado

    
    def ObtenerPropietario(self, dni):
        consulta = "SELECT * FROM propietario_mascota WHERE dni = ?"
        self.cursor.execute(consulta, (dni,))
        return self.cursor.fetchone()
    
    def Login(self, dni_ingresado, contraseña_ingresada):
        if not validar_dni(dni_ingresado):
            return None

        self.cursor.execute(
            "SELECT `id_propietario`, `dni`, `contraseña` FROM `propietario_mascota` WHERE dni = ? AND contraseña = ?",
            (dni_ingresado, contraseña_ingresada)
        )
        resultado = self.cursor.fetchone()
        if resultado is not None:
            return resultado[0]
        else:
            return None
        
    def Login_veterinario(self, dni_ingresado, contraseña_ingresada):
        if not validar_dni(dni_ingresado):
            return None

        self.cursor.execute(
            "SELECT `dni`, `contraseña` FROM `veterinario` WHERE dni = ? AND contraseña = ?",
            (dni_ingresado, contraseña_ingresada)
        )
        resultado = self.cursor.fetchone()
        if resultado is not None:
            return resultado[0]
        else:
            return None
        
    def Login_secretaria(self, dni_ingresado, contraseña_ingresada):
        if not validar_dni(dni_ingresado):
            return None

        self.cursor.execute(
            "SELECT `dni`, `contraseña` FROM `secretaria` WHERE dni = ? AND contraseña = ?",
            (dni_ingresado, contraseña_ingresada)
        )
        resultado = self.cursor.fetchone()
        if resultado is not None:
            return resultado[0]
        else:
            return None
        
    def crear_turno(self, id_mascota, doctor, fecha, hora, estado):
        try:
            self.cursor.execute(
                "INSERT INTO turnos (id_mascota, doctor, fecha, hora, estado) VALUES (?, ?, ?, ?, ?)",
                (id_mascota, doctor, fecha, hora, estado)
            )
            self.conexion.commit()
        except sqlite3.Error as e:
            print("Error al insertar en la base de datos:", e)
            
    def leer_turnos_mascota(self, ids_mascotas):
        ids_mascotas_str = ','.join(map(str, ids_mascotas))
        consulta = f"SELECT * FROM turnos WHERE id_mascota IN ({ids_mascotas_str})"
        self.cursor.execute(consulta)
        
        return self.cursor.fetchall()
    
    def leer_turnos_Nombre_mascota(self):
        query = """
            SELECT turnos.*, mascota.nombre as nombre_mascota
            FROM turnos
            JOIN mascota ON turnos.id_mascota = mascota.id_mascota
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def filtrar_turnos(self, fecha, estado):
        query = "SELECT * FROM turnos WHERE fecha = ? AND estado = ?"
        self.cursor.execute(query, (fecha, estado))
        return self.cursor.fetchall()

        

    def leer_turnos(self):
        self.cursor.execute("SELECT * FROM turnos")
        return self.cursor.fetchall()

    def actualizar_turno(self, id, id_mascota, doctor, fecha, hora,estado):
        self.cursor.execute("UPDATE turnos SET id_mascota=?, doctor=?, fecha=?, hora=?,estado=? WHERE id=?",
            (id_mascota, doctor, fecha, hora, estado,id) 
        )
        self.conexion.commit()

    def borrar_turno(self, id):
        self.cursor.execute("DELETE FROM turnos WHERE id=?", 
            (id,)
        )
        self.conexion.commit()
    
    def mostrarVeterinarios(self):
        try:
            self.cursor.execute("SELECT * FROM veterinario")
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Error al obtener veterinarios: {e}")
            return []
        
    def eliminarVeterinario(self, id_veterinario):
        try:
            query = "DELETE FROM veterinario WHERE id_veterinario = ?"
            self.cursor.execute(query, (id_veterinario,))
            self.conexion.commit()
            print(f"Veterinario con ID {id_veterinario} eliminado exitosamente.")
        except Exception as e:
            print(f"Error al eliminar veterinario: {e}")

    def actualizarVeterinario(self, id_veterinario, nuevo_nombre, nueva_especialidad, nueva_matricula, nuevo_dni):
        try:
            query = """
                UPDATE veterinario
                SET nombre = ?, especializacion = ?, matricula = ?, dni = ?
                WHERE id_veterinario = ?
            """
            self.cursor.execute(query, (nuevo_nombre, nueva_especialidad, nueva_matricula, nuevo_dni, id_veterinario))
            self.conexion.commit()
            print(f"Veterinario con ID {id_veterinario} actualizado exitosamente.")
        except Exception as e:
            print(f"Error al actualizar veterinario: {e}")

    def obtenerVeterinarioPorID(self, id_veterinario):
        try:
            query = "SELECT * FROM veterinario WHERE id_veterinario = ?"
            self.cursor.execute(query, (id_veterinario,))
            veterinario = self.cursor.fetchone()
            return veterinario
        except Exception as e:
            print(f"Error al obtener veterinario por ID: {e}")
            return None

           
    def agregarVeterinario(self, nombre,especializacion,matricula,contraseña,dni):
        self.cursor.execute( "INSERT INTO veterinario (nombre,especializacion,matricula,contraseña,dni) VALUES (?, ?, ?, ?, ?)", 
            (nombre,especializacion,matricula,contraseña,dni)
        )
        self.conexion.commit()
        
    def agregarVacuna(self, id_mascota, nombre_vacuna, fecha_administracion, observacion):
        try:
            self.cursor.execute("INSERT INTO vacuna (id_mascota, nombre_vacuna, fecha_administracion, observacion) VALUES (?, ?, ?, ?)",
                                (id_mascota, nombre_vacuna, fecha_administracion, observacion))
            self.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al agregar la vacuna: {e}")
            return None
    
    def mostrarVacunas(self):
        self.cursor.execute("SELECT * FROM vacuna")
        return self.cursor.fetchall()    
        
    def obtenerVacunasMascota(self, id_mascota):
        consulta = "SELECT * FROM vacuna WHERE id_mascota = ?"
        self.cursor.execute(consulta, (id_mascota,))
        resultados = self.cursor.fetchall()
        return resultados

    def buscarMascota(self,nombre,id_propietario):
        self.cursor.execute("SELECT * FROM mascota WHERE nombre = ? AND id_propietario = ?", 
        (nombre, id_propietario)
        )
        mascota = self.cursor.fetchone()
        return mascota
    
    def obtener_id_propietario_por_nombre(self, nombre_propietario):
        try:
            self.cursor.execute("SELECT id_propietario FROM propietario_mascota WHERE nombre = ?", (nombre_propietario,))
            resultado = self.cursor.fetchone()
            if resultado:
                return resultado[0]
            else:
                return None
        except sqlite3.Error as e:
            print("Error al obtener el ID del propietario:", e)
            return None
        
    def crear_turnoCalendario(self, fecha, hora_cita, motivo,id_mascota):
        try:
            self.cursor.execute(
                "INSERT INTO calendario (fecha, hora_cita, motivo,id_mascota) VALUES (?, ?, ?, ?)",
                (fecha, hora_cita, motivo,id_mascota)
            )
            self.conexion.commit()
            print("El turno del calendario se ha registrado con éxito.")
        except sqlite3.Error as e:
            print("Error al insertar el turno del calendario:", e)
            
    def agendarCirugia(self,id_mascota,id_veterinario,tipo_operacion):
        try:
            self.cursor.execute("INSERT INTO cirugia (`id_mascota`, `id_veterinario`, `tipo_operacion`) VALUES (?, ?, ?)", (id_mascota, id_veterinario, tipo_operacion)
            )
            self.conexion.commit()
            print("La información de la cirugía se ha insertado correctamente.")
        except sqlite3.Error as e:
            print("Error al insertar la cirugía:", e)
            
    def MostrarCirugia(self,id_mascota):
        try:
            self.cursor.execute("SELECT * FROM cirugia WHERE id_mascota = ?",
                                (id_mascota,))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print("Error al obtener las cirugías:", e)
            
    def MostrarNombres_Cirugia(self, id_mascota=None):
        try:
            query = "SELECT cirugia.id_mascota, cirugia.id_veterinario, cirugia.tipo_operacion, mascota.nombre AS nombre_mascota, veterinario.nombre AS nombre_veterinario FROM cirugia "
            query += "INNER JOIN mascota ON cirugia.id_mascota = mascota.id_mascota "
            query += "INNER JOIN veterinario ON cirugia.id_veterinario = veterinario.id_veterinario "
            
            if id_mascota is not None:
                query += "WHERE cirugia.id_mascota = ?"
                self.cursor.execute(query, (id_mascota,))
            else:
                self.cursor.execute(query)

            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print("Error al obtener las cirugías:", e)
                  
            
    def filtrarHistoriaClinica(self, id_mascota,id_propietario):
        try:
            query = """
                SELECT hc.*, m.nombre, m.raza, m.tipo, m.color, m.sexo, m.peso, m.fecha_nacimiento, m.id_propietario
                FROM historiaclinica hc
                JOIN mascota m ON hc.id_mascota = m.id_mascota
                WHERE hc.id_mascota = ? AND m.id_propietario = ?
            """
            self.cursor.execute(query, (id_mascota,id_propietario))
            results = self.cursor.fetchall()
            print("Resultados de la consulta:", results)
            return results
        except sqlite3.Error as e:
            print("Error al filtrar historia clínica:", e)

    def obtenerTodasLasHistoriasClinicas(self):
        try:
            cursor = self.conexion.cursor()
            query = """
                SELECT historiaclinica.*, mascota.*
                FROM historiaclinica
                INNER JOIN mascota ON historiaclinica.id_mascota = mascota.id_mascota
            """

            cursor.execute(query)
            historias = cursor.fetchall()
            return historias
        except Exception as e:
            print(f"Error al obtener todas las historias clínicas: {str(e)}")
        finally:
            cursor.close()

    
    def filtrarHistoriaClinicaPorFecha(self, fecha_inicio,fecha_fin):
        try:
            self.cursor.execute("SELECT hc.*, m.nombre, m.raza, m.tipo, m.color, m.sexo, m.peso, m.fecha_nacimiento, m.id_propietario FROM historiaclinica hc JOIN mascota m ON hc.id_mascota = m.id_mascota WHERE fecha_atencion BETWEEN ? AND ?",
                                (fecha_inicio,fecha_fin))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print("Error al filtrar historia clínica por fecha de atención:", e)
            
    def filtrarHistoriaClinicaPorMotivo(self, palabra_clave):
        try:
            self.cursor.execute("SELECT hc.*, m.nombre, m.raza, m.tipo, m.color, m.sexo, m.peso, m.fecha_nacimiento, m.id_propietario FROM historiaclinica hc JOIN mascota m ON hc.id_mascota = m.id_mascota WHERE motivo LIKE ? ",
                                (f"%{palabra_clave}%",))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print("Error al filtrar historia clínica por Motivo:", e)
            
    def filtrarHistoriaClinicaPorDiagnostico(self, diagnostico):
        try:
            self.cursor.execute("SELECT hc.*, m.nombre, m.raza, m.tipo, m.color, m.sexo, m.peso, m.fecha_nacimiento, m.id_propietario FROM historiaclinica hc JOIN mascota m ON hc.id_mascota = m.id_mascota WHERE diagnostico LIKE ?",
                                (f"%{diagnostico}%",))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print("Error al filtrar historia clínica por Diagnostico:", e)
            
    def crear_HistoriaClinica(self, id_mascota, fecha_atencion, motivo, diagnostico, detalle):
        try:
            self.cursor.execute(
                "INSERT INTO historiaclinica (id_mascota, fecha_atencion, motivo, diagnostico, detalle) VALUES (?, ?, ?, ?, ?)",
                (id_mascota, fecha_atencion, motivo, diagnostico, detalle)
            )
            self.conexion.commit()
            print("Se creó la historia clínica")
        except sqlite3.Error as e:
            print("Error al insertar la historia clínica:", e)

    
    def eliminar_historia_clinica(self,id_hitoria_clinica):
        try:
            self.cursor.execute("DELETE FROM historiaclinica WHERE id_historia_clinica = ?", 
                (id_hitoria_clinica,)
            )
            self.conexion.commit()
            print("Historia clínica eliminada con éxito.")
        except sqlite3.Error as e:
            print("Error al eliminar la historia clínica:", e)
            
    def editar_historia_Clinica(self, id_historia_clinica, nueva_fecha_atencion, nuevo_motivo, nuevo_diagnostico, nuevo_detalle):
        try:
            self.cursor.execute("UPDATE historiaclinica SET fecha_atencion = ?, motivo = ?, diagnostico = ?, detalle = ? WHERE id_historia_clinica = ?", 
                (nueva_fecha_atencion, nuevo_motivo, nuevo_diagnostico, nuevo_detalle, id_historia_clinica)
            )
            self.conexion.commit()
            print("Historia clínica se editó con éxito.")
        except sqlite3.Error as e:
            print("Error al editar la historia clínica:", e)


    def mostrarCalendarioUsuario(self, motivo, id_propietario):
        query = "SELECT fecha, hora_cita, motivo, id_mascota FROM calendario WHERE motivo = ? AND id_mascota IN (SELECT id_mascota FROM mascota WHERE id_propietario = ?)"
        print(f"Query: {query}")
        print(f"Params: {motivo}, {id_propietario}")
        self.cursor.execute(query, (motivo, id_propietario))
        result = self.cursor.fetchall()
        print(f"Result: {result}")
        return result
    
    def mostrarFechas(self):
        self.cursor.execute("select * from horas_disponibles")
        return self.cursor.fetchall()  
     
    def mostrarServicios(self):
        self.cursor.execute("select * from servicio")
        return self.cursor.fetchall()  
    
    def MostrarMedicamentos(self, id_mascota):
        try:
            self.cursor.execute("SELECT * FROM medicamento WHERE id_mascota = ?",
                                (id_mascota,))
            resultados = self.cursor.fetchall()
            return resultados
        except sqlite3.Error as e:
            print("Error al obtener medicamentos:", e)
            return []
        
    def ingresarMedicamento(self,id_mascota,nombre,cantidad,marca):
        try:
            self.cursor.execute("INSERT INTO medicamento (id_mascota,nombre,cantidad,marca) VALUES (?,?,?,?)",
                            (id_mascota,nombre,cantidad,marca))
            self.conexion.commit()
        except sqlite3.Error as e:
            print("Error al insertar la medicacion:", e)
        
    def mostrar_mascotas_del_usuario(self, id_propietario):
        try:
            self.cursor.execute("SELECT * FROM mascota WHERE id_propietario = ?", (id_propietario,))
            mascotas = self.cursor.fetchall()
            return mascotas
        except sqlite3.Error as e:
            print("Error al obtener las mascotas del Propietario:", e)
            return None
        
    def mostrar_mascotas_del_usuario_id(self, id_propietario):
        try:
            self.cursor.execute("SELECT id_mascota FROM mascota WHERE id_propietario = ?", (id_propietario))
            mascotas = self.cursor.fetchall()
            return mascotas
        except sqlite3.Error as e:
            print("Error al obtener las mascotas del Propietario:", e)
            return None
        
    def mostrar_mascotas_del_usuario_datosCompletos(self, id_propietario):
        try:
            self.cursor.execute("SELECT * FROM mascota WHERE id_propietario = ?", (id_propietario,))
            mascotas = self.cursor.fetchall()
            return mascotas
        except sqlite3.Error as e:
            print("Error al obtener las mascotas del Propietario:", e)
            return None
    
    def mostrar_propietario_del_usuario_datosCompletos(self, id_propietario):
        try:
            self.cursor.execute("SELECT * FROM propietario_mascota WHERE id_propietario = ?", (id_propietario,))
            propietario = self.cursor.fetchall()
            return propietario
        except sqlite3.Error as e:
            print("Error al obtener el propietario:", e)
            return None


    def mostrar_mascotasGuarderia(self, id_usuario):
        try:
            self.cursor.execute("SELECT id_mascota,nombre, tipo, raza FROM mascota WHERE id_propietario = ?",
                                (id_usuario,))
            mascotas = self.cursor.fetchall()
            if mascotas:
                return mascotas
            else:
                return [] 
        except sqlite3.Error as e:
            print("Error al obtener las mascotas del Propietario:", e)
            return []  


    def mostrarAnimalesInternados(self, id_mascota):
        try:
            self.cursor.execute("""
                SELECT internacion.*, (SELECT nombre FROM mascota WHERE id_mascota = ?) as nombre_mascota
                FROM internacion
                WHERE id_mascota = ?
            """, (id_mascota,))
            registros = self.cursor.fetchall()

            columnas = [desc[0] for desc in self.cursor.description]
            resultados = [dict(zip(columnas, registro)) for registro in registros]

            return resultados
        except sqlite3.Error as e:
            print("Error:", e)
            
    def obtenerTodosInternacion(self):
        try:
            self.cursor.execute("""SELECT * FROM internacion""")
            registros = self.cursor.fetchall()

            if registros:
                columnas = [desc[0] for desc in self.cursor.description]
                resultados = [dict(zip(columnas, registro)) for registro in registros]
                return resultados
            else:
                print("No hay registros en la tabla internacion.")
                return []
        except sqlite3.Error as e:
            print("Error:", e)
            return []

    def eliminar_internacion(self, id_internacion):
        try:
            self.cursor.execute("""DELETE FROM internacion WHERE id_internacion = ?""", (id_internacion,))
            self.conexion.commit()
            return True
        except sqlite3.Error as e:
            print("Error al eliminar internación:", e)
            return False
        
    def editar_internacion(self, id_internacion, nuevos_fecha, nuevo_motivo, nuevo_duracion, nuevo_estado_solicitud, nuevo_id_mascota):
        try:
            self.cursor.execute("""
                UPDATE internacion 
                SET fecha = ?, motivo = ?, duracion = ?, estado_solicitud = ?, id_mascota = ? 
                WHERE id_internacion = ?
            """, (nuevos_fecha, nuevo_motivo, nuevo_duracion, nuevo_estado_solicitud, nuevo_id_mascota, id_internacion))

            self.conexion.commit()
            print("Edición exitosa")
            return True
        except Exception as e:
            print("Error en editar_internacion:", e)
            return False



    def obtener_datos_internacion_por_id(self, id_internacion):
        try:
            self.cursor.execute("""
                SELECT fecha, motivo, duracion, estado_solicitud, id_mascota
                FROM internacion
                WHERE id_internacion = ?
            """, (id_internacion,))
            datos_internacion = self.cursor.fetchone()

            return datos_internacion

        except sqlite3.Error as e:
            print("Error al obtener datos de internación:", e)
            return None

    def ingresar_reserva(self, id_mascota, fecha_reserva, motivo):
        try:
            self.cursor.execute("INSERT INTO reserva (id_mascota, fecha_reserva, motivo) VALUES (?, ?, ?)",
                                (id_mascota, fecha_reserva, motivo))
            self.conexion.commit()
            print("Reserva ingresada con éxito.")
        except sqlite3.Error as e:
            print("Error al ingresar la reserva:", e)

    def cancelar_reserva(self, id_reserva):
        try:
            self.cursor.execute("SELECT id_reserva FROM reserva WHERE id_reserva = ?", (id_reserva,))
            reserva_existente = self.cursor.fetchone()

            if reserva_existente:
                self.cursor.execute("DELETE FROM reserva WHERE id_reserva = ?", (id_reserva,))
                self.conexion.commit()
                return "Reserva cancelada con éxito."
            else:
                return "La reserva no existe."
        except sqlite3.Error as e:
            print("Error al cancelar la reserva:", e)
            return "Error al cancelar la reserva."
    
    def verTurnosGuarderia(self, id_mascota):
        query = "SELECT * FROM reserva WHERE id_mascota = ?"
        self.cursor.execute(query, (id_mascota,))
        return self.cursor.fetchall()
    
    def verTODOSTurnosGuarderia(self,):
        query = "SELECT * FROM reserva "
        self.cursor.execute(query,)
        return self.cursor.fetchall()
    
    def verTurnosCalendario(self, id_mascota):
        query = "SELECT * FROM calendario WHERE id_mascota = ?"
        self.cursor.execute(query, (id_mascota,))
        return self.cursor.fetchall()
    
    def verTODOSTurnosCalendario(self,):
        query = "SELECT * FROM calendario"
        self.cursor.execute(query,)
        return self.cursor.fetchall()
        

    def mostrarCalendario(self, motivo1, motivo2):
        try:
            consulta = "SELECT * FROM calendario WHERE motivo = ? OR motivo = ?"
            self.cursor.execute(consulta, (motivo1, motivo2))
            
            registros = self.cursor.fetchall()
            self.conexion.commit()
            return registros 
        except sqlite3.Error as e:
            print("Error:", e)

    def IngresarCampaña(self, nombre, fecha, suministro,direccion):
        try:
            self.conexion.execute("INSERT INTO campaña (nombre, fecha, suministro,direccion) VALUES (?, ?, ?,?)", 
                                  (nombre, fecha, suministro, direccion))
            self.conexion.commit()
            print("Datos ingresados con exito")
        except sqlite3.Error as e:
            print("Error al insertar la campaña:", e)
            
    def MostrarCampaña(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM campaña")
            result = cursor.fetchall()
            cursor.close()
            return result
        except sqlite3.Error as e:
            print("Error:", e)
            return None
        
    def borrarCampaña(self, id_campaña):
        try:
            query = """
                DELETE FROM campaña
                WHERE id_campaña = ?
            """
            self.cursor.execute(query, (id_campaña,))
            self.conexion.commit()
            print(f"Campaña con ID {id_campaña} eliminada exitosamente.")
        except Exception as e:
            print(f"Error al eliminar campaña: {e}")

    def actualizarCampaña(self, id_campaña, nuevo_nombre, nueva_fecha, nuevo_suministro, nuevo_direccion):
        try:
            query = """
                UPDATE campaña
                SET nombre = ?, fecha = ?, suministro = ?, direccion = ?
                WHERE id_campaña = ?
            """
            self.cursor.execute(query, (nuevo_nombre, nueva_fecha, nuevo_suministro, nuevo_direccion, id_campaña))
            self.conexion.commit()
            print(f"Campaña con ID {id_campaña} actualizada exitosamente.")
        except Exception as e:
            print(f"Error al actualizar campaña: {e}")
            
    def MostrarinscriptoAlaCampaña(self):
        self.cursor.execute("SELECT * from inscriptoAlaCampaña")
        return self.cursor.fetchall()  
            
        
    def mostrar_provincias(self):
        self.cursor.execute("SELECT id_provincia, nombre_provincia FROM provincia")
        provincias = self.cursor.fetchall()

        for provincia in provincias:
            print(f"{provincia[0]}) {provincia[1]}")

    def mostrar_veterinarias(self):
        try:
            self.cursor.execute("SELECT * FROM veterinaria")
            veterinarias = self.cursor.fetchall()
            return veterinarias
        except sqlite3.Error as e:
            print("Error al obtener veterinarias:", e)
            return None

    def obtenerDetallesVeterinaria(self, id_veterinaria):
        try:
            self.cursor.execute("SELECT * FROM veterinaria WHERE id_veterinaria=?", 
                                (id_veterinaria,))
            veterinaria = self.cursor.fetchone()
            return veterinaria
        except sqlite3.Error as e:
            print("Error al obtener detalles de la veterinaria:", e)
            return None

    def obtenerStockPorSucursal(self, id_veterinaria):
        try:
            self.cursor.execute("SELECT * FROM stock WHERE id_veterinaria = ?",
                                (id_veterinaria,))
            result = self.cursor.fetchall()
            self.conexion.commit() 
            return result
        except sqlite3.Error as e:
            print("Error:", e)
            return None

    

    def mostrar_procedimientos(self, id_veterinaria):
        self.cursor.execute("SELECT id_procedimiento, nombre_procedimiento FROM procedimiento WHERE id_veterinaria = ?", (id_veterinaria,))
        procedimientos = self.cursor.fetchall()

        for procedimiento in procedimientos:
            print(f"{procedimiento[0]}) {procedimiento[1]}")
            
    def insertar_internacion(self, fecha, motivo, duracion, estado_solicitud, id_mascota):
        consulta = """INSERT INTO internacion (fecha, motivo, duracion, estado_solicitud, id_mascota)VALUES (?, ?, ?, ?, ?)"""
        try:
            self.cursor.execute(consulta, (fecha, motivo, duracion, estado_solicitud, id_mascota))
            self.conexion.commit()
            print("Inserción exitosa en la tabla internacion.")
        except Exception as e:
            print(f"Error al insertar en la tabla internacion: {e}")
    
    
    def obtener_internaciones_usuario(self, id_propietario):
        consulta = """SELECT i.*
                    FROM internacion i
                    JOIN mascota m ON i.id_mascota = m.id_mascota
                    WHERE m.id_propietario = ?;
                    """
        internaciones = self.cursor.execute(consulta, (id_propietario,)).fetchall()
        return internaciones if internaciones else [] 


    def insertar_estudio(self, id_mascota, radiografia, documentos_varios):
        self.cursor.execute('INSERT INTO estudio (id_mascota, radiografia, documentos_varios) VALUES (?, ?, ?)',
                            (id_mascota, radiografia, documentos_varios))
        self.conexion.commit()
        
    def mostrarEstudios(self):
        self.cursor.execute('SELECT * FROM estudio')
        resultados = self.cursor.fetchall()
        return resultados

    
    def obtener_estudio_por_id(self, id_estudio):
        self.cursor.execute('SELECT * FROM estudio WHERE id_estudio = ?', (id_estudio,))
        estudio = self.cursor.fetchone()
        return estudio

    

    def actualizar_datos_propietario(self, id_propietario, nombre, apellido, dni, direccion, telefono, mail, contrasena):
        try:
            consulta = """
                UPDATE propietario_mascota
                SET nombre=?, apellido=?, dni=?, direccion=?, telefono=?, mail=?, contraseña=?
                WHERE id_propietario=?
            """
            datos = (nombre, apellido, dni, direccion, telefono, mail, contrasena, id_propietario)
            self.cursor.execute(consulta, datos)
            self.conexion.commit()
            return True 
        except Exception as e:
            print(f"Error al actualizar datos del propietario: {e}")
            return False 
        
    def actualizar_datos_mascota(self, id_mascota, nombre, raza, tipo, color, sexo, peso, fecha_nacimiento, observacion, n_microchip):
        try:
            consulta = """
                UPDATE mascota
                SET nombre=?, raza=?, tipo=?, color=?, sexo=?, peso=?, fecha_nacimiento=?, observacion=?, n_microchip=?
                WHERE id_mascota=?
            """
            datos = (nombre, raza, tipo, color, sexo, peso, fecha_nacimiento, observacion, n_microchip, id_mascota)
            self.cursor.execute(consulta, datos)
            self.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar datos de la mascota: {e}")
            return False

    def MostrarStock_Vacunas(self, categoria='Vacuna'):
        try:
            self.cursor.execute("SELECT * FROM stock WHERE categoria = ?", (categoria,))
            registros = self.cursor.fetchall()
            self.conexion.commit()
            #print(registros)
            return registros
        except Exception as e:
            print(f"Error al obtener datos: {e}")
            return []


    def verificarPertenenciaMascota(self, id_mascota, id_propietario):
            consulta = "SELECT id_propietario FROM mascota WHERE id_mascota = ?"
            self.cursor.execute(consulta, (id_mascota,))
            resultado = self.cursor.fetchone()

            if resultado and resultado[0] == id_propietario:
                return True
            else:
                return False
            
            
    def CerrarConexion(self):
        self.cursor.close()
        self.conexion.close()
        