// =============================================
// CONFIGURACIÓN DE DATATABLES (INICIALIZACIÓN MANUAL)
// =============================================

// ❌ ELIMINA O COMENTA ESTA SECCIÓN QUE CAUSA EL ERROR
/*
$(document).ready(function() {
    $('.datatable').DataTable({
        language: {
            "sProcessing": "Procesando...",
            "sLengthMenu": "Mostrar _MENU_ registros",
            "sZeroRecords": "No se encontraron resultados",
            "sEmptyTable": "Ningún dato disponible",
            "sInfo": "Mostrando registros del _START_ al _END_ de un total de _TOTAL_",
            "sInfoEmpty": "Mostrando registros del 0 al 0 de un total de 0",
            "sInfoFiltered": "(filtrado de un total de _MAX_ registros)",
            "sSearch": "Buscar:",
            "sLoadingRecords": "Cargando...",
            "oPaginate": {
                "sFirst": "Primero",
                "sLast": "Último",
                "sNext": "Siguiente",
                "sPrevious": "Anterior"
            }
        },
        pageLength: 10,
        responsive: true,
        autoWidth: false
    });
});
*/

// ✅ SOLO MANTÉN ESTA FUNCIÓN GLOBAL
function confirmarEliminacion(url, mensaje) {
    Swal.fire({
        title: '¿Eliminar registro?',
        text: mensaje || '¿Estás seguro de eliminar este registro?',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#d33',
        cancelButtonColor: '#3085d6',
        confirmButtonText: 'Sí, eliminar',
        cancelButtonText: 'Cancelar'
    }).then((result) => {
        if (result.isConfirmed) {
            window.location.href = url;
        }
    });
    return false;
}
