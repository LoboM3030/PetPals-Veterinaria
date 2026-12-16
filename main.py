from flask import Flask, render_template, redirect, url_for, request, session
from werkzeug.utils import secure_filename
import os
import sqlite3
from Validaciones.validaciones import validar_dni
from Validaciones.validaciones import validar_turnos
from Validaciones.validaciones import validar_calendario
from Validaciones.validaciones import validar_guarderia
from Validaciones.validaciones import validar_internacion
from Validaciones.validaciones import validar_turnos
from Validaciones.validaciones import validar_cirugia
from Conexion.bd import Conexion

app = Flask(__name__)
nombreBD = "petpals.db"
conexion = Conexion(nombreBD)
conexion.crearTablaCalendario()
conexion.crearTablahoras_disponibles()
conexion.crearTablaReserva()
conexion.crearTablaguarderia()
conexion.crearTablaTurno()
conexion.crearTablaInternacion()
conexion.crearTablaDocumentos_mascota()
conexion.crearTablaMascota()
conexion.crearTablaPropietario()
conexion.crearTablaVacunas()
conexion.crearTablaCirugias()
conexion.crearTablaDireccion()
conexion.crearTablaSecretaria()
conexion.crearTablaMedicamentos()
conexion.crearTablaVeterinario()
conexion.crearTablaHistoria_clinica()
conexion.crearTablaInternacion()
conexion.crearTablaMensaje()
conexion.crearTablaServicio()
conexion.crearTablaVeterinaria()
conexion.crearTablaReserva()
conexion.crearTablaStock()
conexion.crearTablaCampaña()
conexion.crearTablaInscriptosAlaCampaña()
conexion.crearTablaProvincias()
conexion.crearTablaProcedimientos()
conexion.crearTablaVeterinarias()
conexion.crearTablaPerfiles()
conexion.CerrarConexion()
app.debug = True
app.secret_key = 'PetPals'

UPLOAD_FOLDER = 'upload'  
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/pagina_vacunacion', methods=['GET', 'POST'])
def pagina_vacunacion():
    id_propietario = session.get('id_propietario')
    mensaje_resultado = None
    turnos = None

    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)  
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        ruta_imagen_propietario = conexion.obtenerRutaImagenPropietario(id_propietario)
        ids_mascotas = [mascota[0] for mascota in mascotas]
        ruta_imagen_mascota = [conexion.mostrarImagenMascota(id_mascota) for id_mascota in ids_mascotas]
        print(ruta_imagen_mascota)
        veterinarios = conexion.mostrarVeterinarios()
        

        if request.method == 'POST':
            id_mascota = request.form.get('id_mascota')
            doctor = request.form.get('veterinario')
            fecha = request.form.get('dia')  
            hora = request.form.get('hora') 
            estado = "Pendiente" 

            if validar_turnos(id_mascota, doctor, fecha, hora, estado):
                try:
                    conexion.crear_turno(id_mascota, doctor, fecha, hora, estado)
                    turnos = conexion.leer_turnos_mascota(id_mascota)
                    mensaje_resultado = "Turno creado exitosamente."
                except Exception as e:
                    print("Error:", e)
                    mensaje_resultado = "Error al procesar la solicitud."
            else:
                print("Datos de turno no válidos.")
                mensaje_resultado = "Por favor, complete todos los campos antes de enviar la solicitud."

        conexion.CerrarConexion()
        return render_template('pagina_vacunacion.html', ruta_imagen_mascota=ruta_imagen_mascota,mascotas=mascotas, veterinarios=veterinarios, turnos=turnos, mensaje_resultado=mensaje_resultado,ruta_imagen_propietario=ruta_imagen_propietario)
    else:
        return redirect(url_for('login'))
    
@app.route('/subir_imagen', methods=['POST'])
def subir_imagen():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)  
    if request.method == 'POST':
        id_mascota = int(request.form['id_mascota'])
        id_propietario = int(request.form['id_propietario'])
        id_veterinario = int(request.form['id_veterinario'])
        id_secretaria = int(request.form['id_secretaria'])
        ruta_imagen_perfil = request.form['ruta_imagen_perfil']

        if conexion.insertarImagenPerfil(id_mascota, id_propietario, id_veterinario, id_secretaria, ruta_imagen_perfil):
            return "Imagen insertada exitosamente."
        else:
            return "Error al insertar la imagen."
    return render_template('pagina_vacunacion.html')

        
        
@app.route('/procesar_formulario', methods=['POST'])
def procesar_formulario():
    seleccion_rol = request.form.get('rol')

    if seleccion_rol == 'propietario':
        dni_ingresado = request.form.get('usuario')
        contraseña_ingresada = request.form.get('password')

        if not validar_dni(dni_ingresado):
            mensaje_error = "DNI inválido"
            return render_template('login.html', mensaje=mensaje_error)

        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)  
        id_propietario = conexion.Login(dni_ingresado, contraseña_ingresada)
        nombre = conexion.ObtenerPropietarioporNombre(id_propietario)
        if id_propietario is not None:
            session['id_propietario'] = id_propietario
            session['nombre'] = nombre
            return redirect(url_for('pagina_propietario', nombre=nombre))
        else:
            mensaje_error = "Inicio de sesión fallido. Verifica tu usuario y contraseña."
            return render_template('login.html', mensaje=mensaje_error)

    elif seleccion_rol == 'veterinario':
        dni_ingresado = request.form.get('usuario')
        contraseña_ingresada = request.form.get('password')

        if not validar_dni(dni_ingresado):
            mensaje_error = "DNI inválido"
            return render_template('login.html', mensaje=mensaje_error)

        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)  
        id_veterinario = conexion.Login_veterinario(dni_ingresado, contraseña_ingresada)
        nombre = conexion.ObtenerVeterinarioporNombre(id_veterinario)
        if id_veterinario is not None:
            session['id_veterinario'] = id_veterinario
            session['nombre'] = nombre
            return redirect(url_for('pagina_veterinario'))
        else:
            mensaje_error = "Inicio de sesión fallido. Verifica tu usuario y contraseña."
            return render_template('login.html', mensaje=mensaje_error)

    elif seleccion_rol == 'secretario':
        dni_ingresado = request.form.get('usuario')
        contraseña_ingresada = request.form.get('password')

        if not validar_dni(dni_ingresado):
            mensaje_error = "DNI inválido"
            return render_template('login.html', mensaje=mensaje_error)

        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)  
        id_secretaria = conexion.Login_secretaria(dni_ingresado, contraseña_ingresada)
        nombre = conexion.ObtenerSecretarioporNombre(id_secretaria)
        if id_secretaria is not None:
            session['id_secretaria'] = id_secretaria
            session['nombre'] = nombre
            return redirect(url_for('pagina_secretario'))
        else:
            mensaje_error = "Inicio de sesión fallido. Verifica tu usuario y contraseña."
            return render_template('login.html', mensaje=mensaje_error)
    else:
        return redirect(url_for('otra_pagina'))


@app.route('/pagina_propietario')
def pagina_propietario():
    id_propietario = session.get('id_propietario')
    
    if id_propietario:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)

        ruta_imagen_propietario = conexion.obtenerRutaImagenPropietario(id_propietario)
        

        conexion.CerrarConexion()

        return render_template('pagina_propietario.html', ruta_imagen_propietario=ruta_imagen_propietario)
    else:
        return redirect(url_for('login'))

@app.route('/pagina_informes')
def pagina_informes():
    return render_template('pagina_informes.html')

@app.route('/pagina_estudios_varios', methods=['GET', 'POST'])
def pagina_estudios_varios():
    id_propietario = session.get('id_propietario')
    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        mensaje_resultado = None

        if request.method == 'POST':
            id_mascota = request.form['id_mascota']
            archivo = request.files['archivo']

            conexion.insertar_estudio(id_mascota, archivo.filename, archivo.read())

            mensaje_resultado = "Archivo subido con éxito"

        conexion.CerrarConexion()
        return render_template('pagina_estudios_varios.html', mascotas=mascotas, mensaje_resultado=mensaje_resultado)
    else:
        return redirect(url_for('login'))
    
@app.route('/pagina_veterinario')
def pagina_veterinario():
    id_veterinario = session.get('id_veterinario')
    
    if id_veterinario:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)

        ruta_imagen_veterinario = conexion.obtenerRutaImagenVeterinario(id_veterinario)

        conexion.CerrarConexion()

        return render_template('pagina_veterinario.html', ruta_imagen_veterinario=ruta_imagen_veterinario)
    else:
        return redirect(url_for('login'))
    

@app.route('/pagina_secretario')
def pagina_secretario():
    return render_template('pagina_secretario.html')

@app.route('/otra_pagina')
def otra_pagina():
    return render_template('otra_pagina.html')


@app.route('/pagina_cirugias', methods=['GET', 'POST'])
def pagina_cirugias():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)
    mascotas = conexion.ObtenertodasMascota()
    veterinarios = conexion.mostrarVeterinarios()
    historias = conexion.obtenerTodasLasHistoriasClinicas()
    
    internaciones = conexion.obtenerTodosInternacion()
    #print(internaciones)  
    mensaje_resultado = None  

    if request.method == 'POST':
        id_mascota = request.form['id_mascota']
        id_veterinario = request.form['id_veterinario']
        tipo_operacion = request.form['tipo_operacion']

        if validar_cirugia(id_mascota, id_veterinario, tipo_operacion):  
            conexion.agendarCirugia(id_mascota, id_veterinario, tipo_operacion)
            mensaje_resultado = "Cirugía agendada con éxito."
        else:
            mensaje_resultado = "Error: Verifica que todos los campos estén completos."

    cirugias = conexion.MostrarNombres_Cirugia()  
    conexion.CerrarConexion()
    
    return render_template('pagina_cirugias.html', cirugias=cirugias, mensaje_resultado=mensaje_resultado, mascotas=mascotas, veterinarios=veterinarios,historias=historias,internaciones=internaciones)


@app.route('/editar_internacion/<int:id_internacion>', methods=['GET', 'POST'])
def editar_internacion(id_internacion):
    exito = False
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)

    if request.method == 'POST':
        nuevos_datos = {
            'nueva_fecha': request.form.get('fecha'),
            'nuevo_motivo': request.form.get('motivo'),
            'nuevo_duracion': request.form.get('duracion'),
            'nuevo_estado_solicitud': request.form.get('estado_solicitud'),
            'nuevo_id_mascota': request.form.get('id_mascota'),
        }

        try:
            exito = conexion.editar_internacion(
                id_internacion,
                nuevos_datos['nueva_fecha'],
                nuevos_datos['nuevo_motivo'],
                nuevos_datos['nuevo_duracion'],
                nuevos_datos['nuevo_estado_solicitud'],
                nuevos_datos['nuevo_id_mascota']
            )
        except sqlite3.Error as e:
            print("Error en editar_internacion:", e)

    internaciones = conexion.obtenerTodosInternacion()
    conexion.CerrarConexion()

    return redirect(url_for('pagina_cirugias', exito=exito, internaciones=internaciones))



@app.route('/pagina_internacion', methods=['GET', 'POST'])
def pagina_internacion():
    id_propietario = session.get('id_propietario')

    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        ids_mascotas = [mascota[0] for mascota in mascotas]
        
        if request.method == 'POST':
            fecha = request.form.get('fecha')
            motivo = request.form.get('motivo')
            duracion = None
            estado_solicitud = 'pendiente'
            id_mascota = request.form.get('paciente')
            
            if validar_internacion(fecha, motivo, id_mascota):
                conexion.insertar_internacion(fecha, motivo, duracion, estado_solicitud, id_mascota)
                mensaje_resultado = "Solicitud recibida exitosamente"
            else:
                mensaje_resultado = "Todos los campos son obligatorios - Revisa la fecha"
        else:
            mensaje_resultado = None

        internaciones = conexion.mostrarAnimalesInternados(ids_mascotas[0])

        conexion.CerrarConexion()
        return render_template('pagina_internacion.html', mascotas=mascotas, internaciones=internaciones, mensaje_resultado=mensaje_resultado)
    else:
        return redirect(url_for('login'))



@app.route('/pagina_servicios')
def pagina_servicios():
    return render_template('pagina_servicios.html')


@app.route('/pagina_baño', methods=['GET', 'POST'])
def pagina_baño():
    id_propietario = session.get('id_propietario')
    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        motivo = "Solicitud de Turno para Baño"
        mensaje_resultado = None
        agenda = None  
        if request.method == 'POST':
            fecha = request.form.get('fecha')
            hora_cita = request.form.get('hora_cita')
            id_mascota = request.form.get('paciente')
            if validar_calendario(fecha, hora_cita, motivo, id_mascota):
                conexion.crear_turnoCalendario(fecha, hora_cita, motivo, id_mascota)
                agenda = conexion.mostrarCalendarioUsuario(motivo, id_propietario)
                conexion.CerrarConexion()
                mensaje_resultado = "Turno creado exitosamente"
            else:
                mensaje_resultado = "Todos los campos son obligatorios"
        return render_template('pagina_baño.html', mascotas=mascotas, mensaje_resultado=mensaje_resultado, agenda=agenda)
    else:
        return redirect(url_for('login'))



@app.route('/pagina_paseo', methods=['GET', 'POST'])
def pagina_paseo():
    id_propietario = session.get('id_propietario')
    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        motivo = "Solicitud de Turno por Paseo"
        mensaje_resultado = None
        agenda = None
        if request.method == 'POST':
            fecha = request.form.get('fecha')
            hora_cita = request.form.get('hora_cita')
            id_mascota = request.form.get('paciente')
            if validar_calendario(fecha, hora_cita, motivo, id_mascota):
                conexion.crear_turnoCalendario(fecha, hora_cita, motivo, id_mascota)
                agenda = conexion.mostrarCalendarioUsuario(motivo, id_propietario)
                conexion.CerrarConexion()
                mensaje_resultado = "Turno creado exitosamente"
            else:
                mensaje_resultado = "Todos los campos son obligatorios"
        return render_template('pagina_paseo.html', mascotas=mascotas,  mensaje_resultado=mensaje_resultado , agenda=agenda)
    else:
        return redirect(url_for('login'))

    
@app.route('/pagina_guarderia', methods=['GET', 'POST'])
def pagina_guarderia():
    id_propietario = session.get('id_propietario')

    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        fechas = conexion.mostrarFechas()
        mensaje_resultado = None
        turnos_guarderia = None  

        if request.method == 'POST':
            id_mascota = request.form.get('paciente')
            fecha_reserva = request.form.get('fecha')
            motivo = request.form.get('motivo')

            if validar_guarderia(id_mascota, fecha_reserva, motivo):
                conexion.ingresar_reserva(id_mascota, fecha_reserva, motivo)
                mensaje_resultado = "Reserva creada exitosamente"
            else:
                mensaje_resultado = "Todos los campos son obligatorios"
            turnos_guarderia = conexion.verTurnosGuarderia(id_mascota)

        conexion.CerrarConexion()
        return render_template('pagina_guarderia.html', mascotas=mascotas, fechas=fechas, turnos_guarderia=turnos_guarderia, mensaje_resultado=mensaje_resultado)

    else:
        return redirect(url_for('login'))


@app.route('/turnos')
def turnos():
    return render_template('turnos.html')

@app.route('/datos_personales', methods=['GET', 'POST'])
def datos_personales():
    id_propietario = session.get('id_propietario')

    if id_propietario is not None:
        nombreBD = 'petpals.db'
        conexion = Conexion(nombreBD)
        mascotas = conexion.mostrar_mascotas_del_usuario(id_propietario=id_propietario)
        propietarios = conexion.mostrar_propietario_del_usuario_datosCompletos(id_propietario=id_propietario)
       
        ids_mascotas = [mascota[0] for mascota in mascotas]
        turnos = conexion.leer_turnos_mascota(ids_mascotas)
        turnos_guarderia = conexion.verTurnosGuarderia(ids_mascotas[0])
        turnos_calendario = conexion.verTurnosCalendario(ids_mascotas[0])
        if request.method == 'POST':
            nombre = request.form.get('nombre')
            apellido = request.form.get('apellido')
            dni = request.form.get('dni')
            direccion = request.form.get('direccion')
            telefono = request.form.get('telefono')
            mail = request.form.get('mail')
            contrasena = request.form.get('contrasena')

            conexion.actualizar_datos_propietario(id_propietario, nombre, apellido, dni, direccion, telefono, mail, contrasena)
            
            nombre_mascota = request.form.get('nombre')
            raza = request.form.get('raza')
            tipo = request.form.get('tipo')
            color = request.form.get('color')
            sexo = request.form.get('sexo')
            peso = request.form.get('peso')
            fecha_nacimiento = request.form.get('fecha_Nacimiento')
            observacion = request.form.get('observacion')
            n_microchip = request.form.get('n_microchip')

            id_mascota = request.form.get('id_mascota')

            conexion.actualizar_datos_mascota(id_mascota, nombre_mascota, raza, tipo, color, sexo, peso, fecha_nacimiento, observacion, n_microchip)

        return render_template('datos_personales.html', mascotas=mascotas, propietarios=propietarios, turnos=turnos, turnos_guarderia=turnos_guarderia,turnos_calendario=turnos_calendario)
    else:
        return render_template('datos_personales.html', mascotas=[], propietarios=[])


@app.route('/login', methods=['GET', 'POST'])
def login():
    
    return render_template("login.html")
         
              

          

@app.route('/registro')
def registro():
    
    return render_template("registro.html")

@app.route('/registrar_propietario',  methods=['GET', 'POST'])
def registrar_propietario():
    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            apellido = request.form['apellido']
            dni = request.form['dni']
            direccion = request.form['direccion']
            telefono = request.form['telefono']
            mail = request.form['mail']
            contraseña = request.form['contraseña']
            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)
            id_propietario = conexion.InsertarPropietario(nombre, apellido, dni, direccion, telefono, mail, contraseña)
            if id_propietario is not None:
                return render_template("registro.html", id_propietario=id_propietario,registro_exitoso=True)
            else:
                mensaje_error = "Error al registrar propietario"
                return render_template("registro.html", mensaje=mensaje_error)

        except Exception as e:
            mensaje_error = f"Error al registrar propietario: {e}"
            return render_template("registro.html", mensaje=mensaje_error)

@app.route('/registrar_mascota',  methods=['GET', 'POST'])
def registrar_mascota():
    if request.method == 'POST':
        try:
            nombre = request.form['nombre_mascota']
            raza = request.form['raza']
            tipo = request.form['tipo']
            color = request.form['color']
            sexo = request.form['sexo']
            peso = request.form['peso']
            fecha_nacimiento = request.form['fecha_nacimiento']
            observacion = request.form['observacion']
            n_microchip = request.form['n_microchip']
            id_propietario = request.form['id_propietario']
            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)
            conexion.InsertarMascota(nombre, raza, tipo, color, sexo, peso, fecha_nacimiento, observacion, n_microchip, id_propietario)

            return render_template("registro.html", id_propietario=id_propietario, registro_exitoso=True)
        except Exception as e:
            mensaje_error = f"Error al registrar tu mascota: {e}"
            return render_template("registro.html", mensaje=mensaje_error)

@app.route('/pagina_seccion_vacunas', methods=['GET', 'POST'])
def pagina_seccion_vacunas():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)
    categoria = "Vacuna"
    mensaje_resultado = None
    propietarios = conexion.ObtenertodosPropietarios()
    mascotas = conexion.ObtenertodasMascota()
    id_mascota_seleccionada = request.form.get('mascota')
    vacunas_usuario = conexion.obtenerVacunasMascota(id_mascota_seleccionada)
    vacunas = conexion.MostrarStock_Vacunas(categoria)
    sucursales = conexion.mostrar_veterinarias()

    if request.method == 'POST':
        id_veterinaria_seleccionada = request.form['id_veterinaria']
        print(f"ID de la veterinaria seleccionada: {id_veterinaria_seleccionada}")

        stock = conexion.obtenerStockPorSucursal(id_veterinaria_seleccionada)
        print("Datos del stock:", stock)
        return render_template('administrarStock.html', sucursales=sucursales, stock=stock)

    elif request.method == 'POST':
        return render_template('pagina_seccion_vacunas.html', mascotas=mascotas, propietarios=propietarios, vacunas=vacunas, vacunas_usuario=vacunas_usuario, mensaje_resultado=mensaje_resultado)
    else:
        return render_template('pagina_seccion_vacunas.html', mascotas=mascotas, propietarios=propietarios, vacunas=vacunas, vacunas_usuario=vacunas_usuario, mensaje_resultado=mensaje_resultado)



@app.route('/pagina_seccion_historiaClinica', methods=['GET', 'POST'])
def pagina_seccion_historiaClinica():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)
    historias = conexion.obtenerTodasLasHistoriasClinicas()
    mascotas = conexion.ObtenertodasMascota()
    mensaje = None
    medicamentos = None  

    if request.method == 'POST':
        try:
            campo_busqueda = request.form.get('campo_busqueda')
            mensaje = ""

            if campo_busqueda == 'id_mascota':
                id_mascota = request.form.get('id_mascota')
                id_propietario = request.form.get('id_propietario')
                historias = conexion.filtrarHistoriaClinica(id_mascota, id_propietario)
                medicamentos = conexion.MostrarMedicamentos(id_mascota)  
            elif campo_busqueda == 'fecha':
                fecha_inicio = request.form.get('fecha_inicio')
                fecha_fin = request.form.get('fecha_fin')
                historias = conexion.filtrarHistoriaClinicaPorFecha(fecha_inicio, fecha_fin)
            elif campo_busqueda == 'palabra_clave':
                palabra_clave = request.form.get('palabra_clave')
                historias = conexion.filtrarHistoriaClinicaPorMotivo(palabra_clave)
            elif campo_busqueda == 'diagnostico':
                diagnostico = request.form.get('diagnostico')
                historias = conexion.filtrarHistoriaClinicaPorDiagnostico(diagnostico)
            else:
                mensaje = "Opción de búsqueda no válida"

            mensaje = "Búsqueda exitosa" if historias else "No se encontraron resultados"
        except Exception as e:
            mensaje = f"Error en la búsqueda: {str(e)}"

        finally:
            conexion.CerrarConexion()

    return render_template('pagina_seccion_historiaClinica.html', historias=historias, mensaje=mensaje, mascotas=mascotas, medicamentos=medicamentos)


@app.route('/buscar_mascota', methods=['GET', 'POST'])
def buscar_mascota():
    mascotas = []
    mensaje = None

    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            mascotas = conexion.ObtenerMascota_filtros(nombre)
        except Exception as e:
            mensaje = f"Error en la búsqueda de mascotas: {str(e)}"
        finally:
            conexion.CerrarConexion()
    return render_template('pagina_seccion_historiaClinica.html', mascotas=mascotas, mensaje=mensaje)



@app.route('/actualizar_historia_clinica/<int:id_hitoria_clinica>', methods=['POST'])
def actualizar_historia_clinica(id_hitoria_clinica):
    if request.method == 'POST':
        fecha_atencion = request.form.get('fecha_atencion')
        motivo = request.form.get('motivo')
        diagnostico = request.form.get('diagnostico')
        detalle = request.form.get('detalle')
        try:
            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)

            conexion.editar_historia_Clinica(id_hitoria_clinica, fecha_atencion, motivo, diagnostico, detalle)

            mensaje = "Historia clínica actualizada correctamente"
        except Exception as e:
            mensaje = f"Error al actualizar la historia clínica: {str(e)}"
        finally:
            conexion.CerrarConexion()

    return redirect(url_for('pagina_seccion_historiaClinica', mensaje=mensaje))



@app.route('/eliminar_historia_clinica/<int:id_hitoria_clinica>', methods=['POST'])
def eliminar_historia_clinica(id_hitoria_clinica):
    if request.method == 'POST':
        try:
            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)
            conexion.eliminar_historia_clinica(id_hitoria_clinica)

            mensaje = "Historia clínica eliminada correctamente"
        except Exception as e:
            mensaje = f"Error al eliminar la historia clínica: {str(e)}"
        finally:
            conexion.CerrarConexion()

    return redirect(url_for('pagina_seccion_historiaClinica', mensaje=mensaje))

@app.route('/crear_historia_clinica', methods=['POST'])
def crear_historia_clinica():
    if request.method == 'POST':
        try:
            id_mascota = request.form.get('id_mascota')
            fecha_atencion = request.form.get('fecha_atencion')
            motivo = request.form.get('motivo')
            diagnostico = request.form.get('diagnostico')
            detalle = request.form.get('detalle')

            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)
            conexion.crear_HistoriaClinica(id_mascota, fecha_atencion, motivo, diagnostico, detalle)
           
            mensaje = "Historia clínica creada correctamente"
        except Exception as e:
            mensaje = f"Error al crear la historia clínica: {str(e)}"
        finally:
            conexion.CerrarConexion()

        return redirect(url_for('pagina_seccion_historiaClinica', mensaje=mensaje))



@app.route('/seccion_Medicamento', methods=['GET', 'POST'])
def seccion_Medicamento():
    mensaje = None
    medicamentos = None
    if request.method == 'POST':
       
        try:
            id_mascota = request.form.get('id_mascota')
            nombre = request.form.get('nombre')
            cantidad = request.form.get('cantidad')
            marca = request.form.get('marca')

            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)
            conexion.ingresarMedicamento(id_mascota,nombre,cantidad,marca)
            medicamentos=conexion.MostrarMedicamentos(id_mascota)

            mensaje = "Medicamento Ingresado Exitosamente"
        except Exception as e:
           mensaje = f"Error al Ingresar Medicamento: {str(e)}"
        finally:
            conexion.CerrarConexion()
    return redirect(url_for('pagina_seccion_historiaClinica',mensaje=mensaje,medicamentos=medicamentos))


@app.route('/seccion_Vacunas', methods=['GET', 'POST'])
def seccion_Vacunas():
    mensaje = None
    medicamentos = None

    if request.method == 'POST':
        try:
            id_mascota = request.form.get('id_mascota')
            nombre_vacuna = request.form.get('nombre_vacuna')
            fecha_administracion = request.form.get('fecha_administracion')
            observacion = request.form.get('observacion')

            nombreBD = 'petpals.db'
            conexion = Conexion(nombreBD)
            id_mascota_seleccionada = request.form.get('mascota')

            vacunas_usuario = conexion.obtenerVacunasMascota(id_mascota_seleccionada)

            conexion.agregarVacuna(id_mascota, nombre_vacuna, fecha_administracion, observacion)
            medicamentos = conexion.MostrarMedicamentos(id_mascota)

            mensaje = "Vacuna Ingresada Exitosamente"
        except sqlite3.IntegrityError as integrity_error:
            mensaje = f"Error de integridad en la base de datos: {str(integrity_error)}"
        except Exception as e:
            mensaje = f"Error al Ingresar la Vacuna: {str(e)}"
        finally:
            if 'conexion' in locals() and conexion:
                conexion.CerrarConexion()

    return redirect(url_for('pagina_seccion_historiaClinica', mensaje=mensaje, medicamentos=medicamentos,vacunas_usuario=vacunas_usuario))


@app.route('/pagina_seccion_Radiografias', methods=['GET', 'POST'])
def pagina_seccion_Radiografias():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)
    mascotas = conexion.ObtenertodasMascota()
    estudios = conexion.mostrarEstudios()
    mensaje = ""

    if request.method == 'POST':
        id_mascota = request.form['id_mascota']
        radiografia = request.files['archivo_radiografia']
        documentos_varios = request.files['archivo_documentos_varios']

        if 'archivo_radiografia' in request.files and 'archivo_documentos_varios' in request.files:
            filename_radiografia = radiografia.filename
            filename_documentos_varios = documentos_varios.filename


            radiografia_path = os.path.join(app.config['UPLOAD_FOLDER'], filename_radiografia)
            documentos_varios_path = os.path.join(app.config['UPLOAD_FOLDER'], filename_documentos_varios)

            radiografia.save(radiografia_path)
            documentos_varios.save(documentos_varios_path)

            conexion.insertar_estudio(id_mascota, radiografia_path, documentos_varios_path)

            mensaje = "Ingreso de datos exitoso"
        else:
            mensaje = "No se proporcionaron archivos"

    conexion.CerrarConexion()
    return render_template('pagina_seccion_Radiografias.html', mascotas=mascotas, mensaje=mensaje, estudios=estudios)


@app.route('/visualizar_turnos_veterinario', methods=['GET', 'POST'])
def visualizar_turnos_veterinario():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)
    propietarios = conexion.ObtenertodosPropietarios()
    mascotas = conexion.ObtenertodasMascota()
    turnos = conexion.leer_turnos()

    filtro_historia_clinica = None
    mensaje_resultado = None

    if request.method == 'POST':
        id_mascota = request.form['mascota']
        id_propietario = request.form['propietario']

        print("ID de mascota:", id_mascota)
        print("ID de propietario:", id_propietario)

        filtro_historia_clinica = conexion.filtrarHistoriaClinica(id_mascota,id_propietario)

        if not filtro_historia_clinica:
            mensaje_resultado = "No se encontraron resultados."

    conexion.CerrarConexion()
    return render_template('visualizar_turnos_veterinario.html', turnos=turnos, mascotas=mascotas, propietarios=propietarios, filtro_historia_clinica=filtro_historia_clinica, mensaje_resultado=mensaje_resultado)

@app.route('/actualizar_turno_veterinario/<int:id>', methods=['POST'])
def actualizar_turno_veterinario(id):
    paciente = request.form['paciente']
    doctor = request.form['doctor']
    fecha = request.form['fecha']
    hora = request.form['hora']
    estado = request.form['estado']

    conexion = Conexion('petpals.db')
    conexion.actualizar_turno(id, paciente, doctor, fecha, hora, estado)
    return redirect(url_for('visualizar_turnos_veterinario'))

@app.route('/borrar_turno_veterinario/<int:id>', methods=['GET', 'POST'])
def borrar_turno_veterinario(id):
    conexion = Conexion('petpals.db')
    conexion.borrar_turno(id)
    return redirect(url_for('visualizar_turnos_veterinario'))

@app.route('/visualizar_turnos')
def visualizar_turnos():
    nombreBD = 'petpals.db'
    conexion = Conexion(nombreBD)
    veterinarios = conexion.mostrarVeterinarios()
    mascotas = conexion.ObtenertodasMascota()
    turnos = conexion.leer_turnos_Nombre_mascota()
    turnos_guarderia = conexion.verTODOSTurnosGuarderia()
    turnos_calendario = conexion.verTODOSTurnosCalendario()
   
    return render_template('visualizar_turnos.html',turnos_calendario=turnos_calendario,turnos_guarderia=turnos_guarderia, turnos=turnos, mascotas=mascotas, veterinarios=veterinarios)

@app.route('/crear_turno', methods=['GET', 'POST'])
def crear_turno():
    conexion = Conexion('petpals.db')
    mensaje_resultado = None

    if request.method == 'POST':
        try:
            id_mascota = request.form['id_mascota']
            doctor = request.form['doctor']
            fecha = request.form['fecha']
            hora = request.form['hora']
            estado = request.form['estado']

            conexion.crear_turno(id_mascota, doctor, fecha, hora, estado)
            mensaje_resultado = "Turno creado exitosamente"
            
            print("Turno creado exitosamente")
            
            return redirect(url_for('visualizar_turnos'))
        except Exception as e:
            mensaje_resultado = f"Error al crear el turno: {str(e)}"
    turnos = conexion.leer_turnos()
    veterinarios = conexion.mostrarVeterinarios()
    mascotas = conexion.ObtenertodasMascota()

    return render_template('visualizar_turnos.html',turnos=turnos, mascotas=mascotas, veterinarios=veterinarios, mensaje_resultado=mensaje_resultado)

@app.route('/actualizar_turno/<int:id>', methods=['POST'])
def actualizar_turno(id):
    id_mascota = request.form['id_mascota']
    doctor = request.form['doctor']
    fecha = request.form['fecha']
    hora = request.form['hora']
    estado = request.form['estado']

    conexion = Conexion('petpals.db')
    conexion.actualizar_turno(id, id_mascota, doctor, fecha, hora, estado)
    return redirect(url_for('visualizar_turnos'))

@app.route('/borrar_turno/<int:id>', methods=['GET', 'POST'])
def borrar_turno(id):
    conexion = Conexion('petpals.db')
    conexion.borrar_turno(id)
    return redirect(url_for('visualizar_turnos'))


@app.route('/ver_turnos_filtrados', methods=['POST'])
def ver_turnos_filtrados():
    conexion = Conexion('petpals.db')
    fecha = request.form.get('fecha')
    estado = request.form.get('estado')
    turnos_filtrados = conexion.filtrar_turnos(fecha, estado)
    turnos = conexion.leer_turnos()
    conexion.CerrarConexion()
    
    return render_template('visualizar_turnos.html', turnos_filtrados=turnos_filtrados, fecha=fecha, estado=estado, turnos_originales=turnos)

@app.route('/ver_turnos_filtrados_veterinarios', methods=['POST'])
def ver_turnos_filtrados_veterinarios():
    conexion = Conexion('petpals.db')
    fecha = request.form.get('fecha')
    estado = request.form.get('estado')
    turnos_filtrados = conexion.filtrar_turnos(fecha, estado)
    turnos = conexion.leer_turnos()
    conexion.CerrarConexion()
    
    return render_template('visualizar_turnos_veterinario.html', turnos_filtrados=turnos_filtrados, fecha=fecha, estado=estado, turnos_originales=turnos)

@app.route('/visualizar_personal')
def visualizar_personal():
    conexion = Conexion('petpals.db')
    veterinarios = conexion.mostrarVeterinarios()
    return render_template('visualizar_personal.html',veterinarios=veterinarios)

@app.route('/agregarVeterinario', methods=['GET', 'POST'])
def agregarVeterinario():
    if request.method == 'POST':
        nombre = request.form['nombre']
        especializacion = request.form['especializacion']
        matricula = request.form['matricula']
        contraseña = request.form['contraseña']
        dni = request.form['dni']
        conexion = Conexion('petpals.db')
        conexion.agregarVeterinario(nombre, especializacion, matricula, contraseña, dni)

        return redirect(url_for('visualizar_personal'))

    return render_template('visualizar_personal.html')

@app.route('/eliminar_veterinario/<int:id>', methods=['GET', 'POST'])
def eliminar_veterinario(id):
    conexion = Conexion('petpals.db')
    conexion.eliminarVeterinario(id)
    
    return redirect(url_for('visualizar_personal'))

@app.route('/actualizar_veterinario/<int:id>', methods=['GET', 'POST'])
def actualizar_veterinario(id):
    conexion = Conexion('petpals.db')
    
    if request.method == 'POST':
        nuevo_nombre = request.form['nombre']
        nueva_especialidad = request.form['especializacion']
        nueva_matricula = request.form['matricula']
        nuevo_dni = request.form['dni']
        
        conexion.actualizarVeterinario(id, nuevo_nombre, nueva_especialidad, nueva_matricula, nuevo_dni)
        
        return redirect(url_for('visualizar_personal'))
    
    veterinario = conexion.obtenerVeterinarioPorID(id)
    
    return render_template('visualizar_personal.html', veterinario=veterinario)


@app.route('/campañasGratuitas')
def campañasGratuitas():
    conexion = Conexion('petpals.db')
    campañas = conexion.MostrarCampaña()
    inscriptos = conexion.MostrarinscriptoAlaCampaña()
    return render_template('campañasGratuitas.html',campañas=campañas,inscriptos=inscriptos)

@app.route('/crear_campaña/', methods=['GET', 'POST'])
def crear_campaña():
    if request.method == 'POST':
        nombre = request.form['nombre']
        fecha = request.form['fecha']
        suministro = request.form['suministro']
        direccion = request.form['direccion']
        conexion = Conexion('petpals.db')
        conexion.IngresarCampaña(nombre, fecha, suministro, direccion)
        return redirect(url_for('campañasGratuitas'))
    return render_template('campañasGratuitas')

@app.route('/borrar_campaña/<int:id>')
def borrar_campaña(id):
    conexion = Conexion('petpals.db')
    conexion.borrarCampaña(id)
    return redirect(url_for('campañasGratuitas'))

@app.route('/actualizar_campaña/<int:id>', methods=['POST'])
def actualizar_campaña(id):
    conexion = Conexion('petpals.db')
    if request.method == 'POST':
        nuevo_nombre = request.form['nombre']
        nueva_fecha = request.form['fecha']
        nuevo_suministro = request.form['suministro']
        nuevo_direccion = request.form['direccion']
        
        conexion.actualizarCampaña(id, nuevo_nombre, nueva_fecha, nuevo_suministro, nuevo_direccion)

    return redirect(url_for('campañasGratuitas'))


@app.route('/administrarStock', methods=['GET', 'POST'])
def administrarStock():
    conexion = Conexion('petpals.db')
    sucursales = conexion.mostrar_veterinarias()

    if request.method == 'POST':
        id_veterinaria_seleccionada = request.form['id_veterinaria']
        print(f"ID de la veterinaria seleccionada: {id_veterinaria_seleccionada}")

        stock = conexion.obtenerStockPorSucursal(id_veterinaria_seleccionada)
        print("Datos del stock:", stock)  
        return render_template('administrarStock.html', sucursales=sucursales, stock=stock)

    return render_template('administrarStock.html', sucursales=sucursales )





if __name__ == '__main__':
    app.run(debug=True)
