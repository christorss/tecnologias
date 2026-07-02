from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
import re

from .models import Tecnico, Curso, Participacion


# =====================================================
# FUNCIONES DE PERMISOS
# =====================================================

def es_admin(user):
    return user.groups.filter(name="Admin").exists()


def es_tecnico(user):
    return user.groups.filter(name="Tecnico").exists()


# =====================================================
# LOGIN
# =====================================================

def login_view(request):
    if request.user.is_authenticated:
        return redirect("inicio")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("inicio")

        return render(request, "login.html", {"error": "Usuario o contraseña incorrectos"})

    return render(request, "login.html")


@login_required
def logout_view(request):
    logout(request)
    return redirect("login")


# =====================================================
# INICIO
# =====================================================

@login_required
def inicio(request):
    return render(request, "inicio.html")


# =====================================================
# TECNICOS - SOLO ADMIN
# =====================================================

@login_required
def listado_tecnicos(request):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")
    
    tecnicos = Tecnico.objects.all()
    return render(request, "listadoTecnicos.html", {"tecnicos": tecnicos})


@login_required
def nuevo_tecnico(request):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")

    if request.method == "POST":
        # Capturando valores del formulario
        cedula = request.POST.get("cedula", "").strip()
        nombres = request.POST.get("nombres", "").strip()
        apellidos = request.POST.get("apellidos", "").strip()
        correo = request.POST.get("correo", "").strip()
        telefono = request.POST.get("telefono", "").strip()
        direccion = request.POST.get("direccion", "").strip()
        especialidad = request.POST.get("especialidad", "").strip()
        institucion = request.POST.get("institucion", "").strip()
        
        # ✅ VALIDACIONES
        errores = False
        
        # Validar cédula
        if not cedula or not cedula.isdigit() or len(cedula) != 10:
            messages.error(request, "La cédula debe tener 10 dígitos numéricos")
            errores = True
        elif Tecnico.objects.filter(cedula=cedula).exists():
            messages.error(request, "Ya existe un técnico con esta cédula")
            errores = True
        
        # Validar nombres
        if not nombres or len(nombres) < 3:
            messages.error(request, "Los nombres deben tener al menos 3 caracteres")
            errores = True
        
        # Validar apellidos
        if not apellidos or len(apellidos) < 3:
            messages.error(request, "Los apellidos deben tener al menos 3 caracteres")
            errores = True
        
        # Validar correo
        if not correo or not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', correo):
            messages.error(request, "Ingrese un correo electrónico válido")
            errores = True
        elif Tecnico.objects.filter(correo=correo).exists():
            messages.error(request, "Ya existe un técnico con este correo electrónico")
            errores = True
        
        # Validar teléfono
        if not telefono or not telefono.isdigit() or len(telefono) < 9 or len(telefono) > 10:
            messages.error(request, "El teléfono debe tener 9-10 dígitos numéricos")
            errores = True
        
        # Validar dirección
        if not direccion or len(direccion) < 5:
            messages.error(request, "La dirección debe tener al menos 5 caracteres")
            errores = True
        
        # Validar especialidad
        if not especialidad:
            messages.error(request, "Debe seleccionar una especialidad")
            errores = True
        
        # Validar institución
        if not institucion or len(institucion) < 3:
            messages.error(request, "La institución debe tener al menos 3 caracteres")
            errores = True
        
        # Si hay errores, volver al formulario
        if errores:
            return render(request, "nuevoTecnico.html")
        
        # Crear el técnico
        Tecnico.objects.create(
            cedula=cedula,
            nombres=nombres.title(),
            apellidos=apellidos.title(),
            correo=correo.lower(),
            telefono=telefono,
            direccion=direccion,
            especialidad=especialidad,
            institucion=institucion
        )

        messages.success(request, "Técnico guardado exitosamente")
        return redirect("listado_tecnicos")

    return render(request, "nuevoTecnico.html")


@login_required
def editar_tecnico(request, id):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")

    tecnico = get_object_or_404(Tecnico, id=id)

    if request.method == "POST":
        # Capturando valores del formulario
        cedula = request.POST.get("cedula", "").strip()
        nombres = request.POST.get("nombres", "").strip()
        apellidos = request.POST.get("apellidos", "").strip()
        correo = request.POST.get("correo", "").strip()
        telefono = request.POST.get("telefono", "").strip()
        direccion = request.POST.get("direccion", "").strip()
        especialidad = request.POST.get("especialidad", "").strip()
        institucion = request.POST.get("institucion", "").strip()
        
        # ✅ VALIDACIONES
        errores = False
        
        # Validar cédula
        if not cedula or not cedula.isdigit() or len(cedula) != 10:
            messages.error(request, "La cédula debe tener 10 dígitos numéricos")
            errores = True
        elif Tecnico.objects.filter(cedula=cedula).exclude(id=id).exists():
            messages.error(request, "Ya existe otro técnico con esta cédula")
            errores = True
        
        # Validar nombres
        if not nombres or len(nombres) < 3:
            messages.error(request, "Los nombres deben tener al menos 3 caracteres")
            errores = True
        
        # Validar apellidos
        if not apellidos or len(apellidos) < 3:
            messages.error(request, "Los apellidos deben tener al menos 3 caracteres")
            errores = True
        
        # Validar correo
        if not correo or not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', correo):
            messages.error(request, "Ingrese un correo electrónico válido")
            errores = True
        elif Tecnico.objects.filter(correo=correo).exclude(id=id).exists():
            messages.error(request, "Ya existe otro técnico con este correo electrónico")
            errores = True
        
        # Validar teléfono
        if not telefono or not telefono.isdigit() or len(telefono) < 9 or len(telefono) > 10:
            messages.error(request, "El teléfono debe tener 9-10 dígitos numéricos")
            errores = True
        
        # Validar dirección
        if not direccion or len(direccion) < 5:
            messages.error(request, "La dirección debe tener al menos 5 caracteres")
            errores = True
        
        # Validar especialidad
        if not especialidad:
            messages.error(request, "Debe seleccionar una especialidad")
            errores = True
        
        # Validar institución
        if not institucion or len(institucion) < 3:
            messages.error(request, "La institución debe tener al menos 3 caracteres")
            errores = True
        
        # Si hay errores, volver al formulario
        if errores:
            return render(request, "editarTecnico.html", {"tecnico": tecnico})
        
        # Actualizar el técnico
        tecnico.cedula = cedula
        tecnico.nombres = nombres.title()
        tecnico.apellidos = apellidos.title()
        tecnico.correo = correo.lower()
        tecnico.telefono = telefono
        tecnico.direccion = direccion
        tecnico.especialidad = especialidad
        tecnico.institucion = institucion
        tecnico.save()

        messages.success(request, "Técnico actualizado exitosamente")
        return redirect("listado_tecnicos")

    return render(request, "editarTecnico.html", {"tecnico": tecnico})


@login_required
def eliminar_tecnico(request, id):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")

    tecnico = get_object_or_404(Tecnico, id=id)
    nombre = f"{tecnico.nombres} {tecnico.apellidos}"
    tecnico.delete()
    messages.success(request, f"Técnico {nombre} eliminado exitosamente")
    return redirect("listado_tecnicos")


# =====================================================
# CURSOS - SOLO ADMIN
# =====================================================

@login_required
def listado_cursos(request):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")
    
    cursos = Curso.objects.all()
    return render(request, "listadoCursos.html", {"cursos": cursos})


@login_required
def nuevo_curso(request):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")

    if request.method == "POST":
        # Capturando valores del formulario
        nombre = request.POST.get("nombre", "").strip()
        descripcion = request.POST.get("descripcion", "").strip()
        horas = request.POST.get("horas", "").strip()
        instructor = request.POST.get("instructor", "").strip()
        fecha_inicio = request.POST.get("fecha_inicio", "").strip()
        fecha_fin = request.POST.get("fecha_fin", "").strip()
        estado = request.POST.get("estado", "").strip()
        
        # ✅ VALIDACIONES
        errores = False
        
        if not nombre:
            messages.error(request, "El nombre del curso es obligatorio")
            errores = True
        
        if not instructor:
            messages.error(request, "El instructor es obligatorio")
            errores = True
        
        try:
            horas_int = int(horas)
            if horas_int <= 0:
                messages.error(request, "Las horas deben ser un número positivo")
                errores = True
        except ValueError:
            messages.error(request, "Las horas deben ser un número válido")
            errores = True
        
        if fecha_inicio and fecha_fin and fecha_fin < fecha_inicio:
            messages.error(request, "La fecha de fin no puede ser anterior a la fecha de inicio")
            errores = True
        
        if errores:
            return render(request, "nuevoCurso.html")
        
        # Crear el curso
        Curso.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            horas=horas,
            instructor=instructor,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            estado=estado
        )

        messages.success(request, "Curso guardado exitosamente")
        return redirect("listado_cursos")

    return render(request, "nuevoCurso.html")


@login_required
def editar_curso(request, id):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")

    curso = get_object_or_404(Curso, id=id)

    if request.method == "POST":
        # Capturando valores del formulario
        nombre = request.POST.get("nombre", "").strip()
        descripcion = request.POST.get("descripcion", "").strip()
        horas = request.POST.get("horas", "").strip()
        instructor = request.POST.get("instructor", "").strip()
        fecha_inicio = request.POST.get("fecha_inicio", "").strip()
        fecha_fin = request.POST.get("fecha_fin", "").strip()
        estado = request.POST.get("estado", "").strip()
        
        # ✅ VALIDACIONES
        errores = False
        
        if not nombre:
            messages.error(request, "El nombre del curso es obligatorio")
            errores = True
        
        if not instructor:
            messages.error(request, "El instructor es obligatorio")
            errores = True
        
        try:
            horas_int = int(horas)
            if horas_int <= 0:
                messages.error(request, "Las horas deben ser un número positivo")
                errores = True
        except ValueError:
            messages.error(request, "Las horas deben ser un número válido")
            errores = True
        
        if fecha_inicio and fecha_fin and fecha_fin < fecha_inicio:
            messages.error(request, "La fecha de fin no puede ser anterior a la fecha de inicio")
            errores = True
        
        if errores:
            return render(request, "editarCurso.html", {"curso": curso})
        
        # Actualizar el curso
        curso.nombre = nombre
        curso.descripcion = descripcion
        curso.horas = horas
        curso.instructor = instructor
        curso.fecha_inicio = fecha_inicio
        curso.fecha_fin = fecha_fin
        curso.estado = estado
        curso.save()

        messages.success(request, "Curso actualizado exitosamente")
        return redirect("listado_cursos")

    return render(request, "editarCurso.html", {"curso": curso})


@login_required
def eliminar_curso(request, id):
    if not es_admin(request.user):
        return HttpResponseForbidden("No tiene permisos.")

    curso = get_object_or_404(Curso, id=id)
    nombre = curso.nombre
    curso.delete()
    messages.success(request, f"Curso {nombre} eliminado exitosamente")
    return redirect("listado_cursos")


# =====================================================
# PARTICIPACIONES - ADMIN Y TECNICO
# =====================================================

@login_required
def listado_participaciones(request):
    participaciones = Participacion.objects.all()
    return render(request, "listadoParticipaciones.html", {"participaciones": participaciones})


@login_required
def nueva_participacion(request):
    tecnicos = Tecnico.objects.all()
    cursos = Curso.objects.all()

    if request.method == "POST":
        # Capturando valores del formulario
        estudiante_id = request.POST.get("estudiante", "").strip()
        curso_id = request.POST.get("curso", "").strip()
        fecha = request.POST.get("fecha", "").strip()
        calificacion = request.POST.get("calificacion", "0").strip()
        
        # ✅ VALIDACIONES
        errores = False
        
        if not estudiante_id:
            messages.error(request, "Debe seleccionar un estudiante")
            errores = True
        
        if not curso_id:
            messages.error(request, "Debe seleccionar un curso")
            errores = True
        
        if not fecha:
            messages.error(request, "La fecha es obligatoria")
            errores = True
        
        if errores:
            return render(request, "nuevaParticipacion.html", {"tecnicos": tecnicos, "cursos": cursos})
        
        # Crear la participación
        Participacion.objects.create(
            estudiante_id=estudiante_id,
            curso_id=curso_id,
            fecha=fecha,
            calificacion=float(calificacion) if calificacion else 0,
            estado=True
        )

        messages.success(request, "Participación guardada exitosamente")
        return redirect("listado_participaciones")

    return render(request, "nuevaParticipacion.html", {"tecnicos": tecnicos, "cursos": cursos})


@login_required
def editar_participacion(request, id):
    participacion = get_object_or_404(Participacion, id=id)
    tecnicos = Tecnico.objects.all()
    cursos = Curso.objects.all()

    if request.method == "POST":
        # Capturando valores del formulario
        estudiante_id = request.POST.get("estudiante", "").strip()
        curso_id = request.POST.get("curso", "").strip()
        fecha = request.POST.get("fecha", "").strip()
        calificacion = request.POST.get("calificacion", "0").strip()
        estado = request.POST.get("estado") == "on"
        
        # ✅ VALIDACIONES
        errores = False
        
        if not estudiante_id:
            messages.error(request, "Debe seleccionar un estudiante")
            errores = True
        
        if not curso_id:
            messages.error(request, "Debe seleccionar un curso")
            errores = True
        
        if not fecha:
            messages.error(request, "La fecha es obligatoria")
            errores = True
        
        if errores:
            return render(request, "editarParticipacion.html", {
                "participacion": participacion,
                "tecnicos": tecnicos,
                "cursos": cursos
            })
        
        # Actualizar la participación
        participacion.estudiante_id = estudiante_id
        participacion.curso_id = curso_id
        participacion.fecha = fecha
        participacion.calificacion = float(calificacion) if calificacion else 0
        participacion.estado = estado
        participacion.save()

        messages.success(request, "Participación actualizada exitosamente")
        return redirect("listado_participaciones")

    return render(request, "editarParticipacion.html", {
        "participacion": participacion,
        "tecnicos": tecnicos,
        "cursos": cursos
    })


@login_required
def eliminar_participacion(request, id):
    if not es_admin(request.user):
        return HttpResponseForbidden("Solo el administrador puede eliminar.")

    participacion = get_object_or_404(Participacion, id=id)
    participacion.delete()
    messages.success(request, "Participación eliminada exitosamente")
    return redirect("listado_participaciones")


# =====================================================
# CERTIFICADOS
# =====================================================

@login_required
def certificado(request):
    participaciones = Participacion.objects.all()
    return render(request, "certificado.html", {"participaciones": participaciones})

def detalle_certificado(request, id):
    participacion = get_object_or_404(Participacion, id=id)
    return render(request, 'detalleCertificado.html', {'p': participacion})

