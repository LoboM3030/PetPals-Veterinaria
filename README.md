# 🐾 PetPals — Sistema Web de Gestión Veterinaria

Aplicación web integral desarrollada en **Python** con **Flask** y base de datos **SQLite (`petpals.db`)** para administrar los procesos clínicos y operativos de una clínica veterinaria. El sistema diferencia vistas y permisos según el rol del usuario (**Propietario**, **Veterinario** y **Secretaría**).

---

## 🚀 Funcionalidades principales

### 🔐 Autenticación y Roles
* Inicio de sesión por **DNI** y contraseña con validación de datos y manejo de sesiones.
* Registro de nuevos propietarios y carga de mascotas (datos generales, peso, fecha de nacimiento y número de microchip).
* Paneles diferenciados para **Propietario**, **Veterinario** y **Secretaría**.

### 🐶 Portal del Propietario
* **Turnos y servicios:** reserva de turnos para vacunación/atención médica, baño, paseo y guardería.
* **Internaciones y estudios:** solicitud de internación, consulta de estado y carga de estudios médicos o documentos de la mascota.
* **Perfil:** visualización y actualización de datos personales, datos de mascotas y agenda de turnos.

### 🩺 Portal del Veterinario
* **Historia clínica:** creación, edición, eliminación y filtrado avanzado (por mascota, propietario, fecha, motivo o diagnóstico).
* **Tratamientos y vacunación:** registro de medicamentos recetados y administración de vacunas.
* **Cirugías e internaciones:** programación de cirugías, seguimiento de internaciones y carga de radiografías/estudios.
* **Agenda:** visualización, filtrado y gestión de turnos médicos.

### 📋 Portal de Secretaría y Administración
* **Gestión de turnos:** creación, modificación, eliminación y filtrado de turnos médicos, de guardería y de calendario.
* **Personal veterinario:** alta, edición y baja de profesionales (especialización, matrícula y DNI).
* **Stock y campañas:** control de stock por sucursal y administración de campañas gratuitas e inscriptos.

---

## 🛠️ Tecnologías utilizadas
* **Backend:** Python, Flask (`render_template`, `session`, `request`, `redirect`)
* **Base de datos:** SQLite (`petpals.db`) mediante capa de conexión propia (`Conexion.bd`)
* **Validaciones:** módulo personalizado (`Validaciones.validaciones`) para DNI, turnos, calendario, guardería, internación y cirugías
* **Frontend:** HTML / Jinja2 (`templates/`) y carga de archivos (`upload/`)
