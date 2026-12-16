function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    const content = document.getElementById('content');
    const menuIcon = document.getElementById('menuIcon');
    if (sidebar.style.transform === 'translateX(0px)') {
        sidebar.style.transform = 'translateX(-250px)';
        menuIcon.innerHTML = '&#9776;';
        content.style.marginLeft = '0'; 
    } else {
        sidebar.style.transform = 'translateX(0px)';
        menuIcon.innerHTML = '&#10006;';
        content.style.marginLeft = '250px';
    }
}

var vacunacionButton = document.querySelector('.cube-button.vacunacion');

    
    vacunacionButton.addEventListener('click', function() {
        var vacunacionUrl = "{{ url_for('pagina_vacunacion') }}";

        window.location.href = vacunacionUrl;
    });


    $(function() {
        $("#calendar").datepicker({
            dateFormat: "yy-mm-dd",
            onSelect: function(dateText, inst) {
                var fechasOcupadas = ["2023-11-20", "2023-11-25"];
                var fechasDisponibles = ["2023-11-21", "2023-11-22", "2023-11-23"];

                var fechasDisponiblesFiltradas = fechasDisponibles.filter(function(fecha) {
                    return fechasOcupadas.indexOf(fecha) === -1;
                });

                var diaSelect = $("#diaSelect");
                diaSelect.empty();

                fechasDisponiblesFiltradas.forEach(function(fecha) {
                    diaSelect.append($("<option>").text(fecha).val(fecha));
                });
            }
        });
    });

    document.addEventListener('DOMContentLoaded', function() {
        document.getElementById('formPropietario').addEventListener('submit', function(event) {
            
        });
    
        document.getElementById('formMascota').addEventListener('submit', function(event) {
            
        });
    });
    