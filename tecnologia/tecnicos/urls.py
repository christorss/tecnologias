from django.contrib import admin
from django.urls import path
from tecnicos import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # AUTH
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('inicio/', views.inicio, name='inicio'),

    # TECNICOS
    path('listadoTecnicos/', views.listado_tecnicos, name='listado_tecnicos'),
    path('nuevoTecnico/', views.nuevo_tecnico, name='nuevo_tecnico'),
    path('editarTecnico/<int:id>/', views.editar_tecnico, name='editar_tecnico'),
    path('eliminarTecnico/<int:id>/', views.eliminar_tecnico, name='eliminar_tecnico'),

    # CURSOS
    path('listadoCursos/', views.listado_cursos, name='listado_cursos'),
    path('nuevoCurso/', views.nuevo_curso, name='nuevo_curso'),
    path('editarCurso/<int:id>/', views.editar_curso, name='editar_curso'),
    path('eliminarCurso/<int:id>/', views.eliminar_curso, name='eliminar_curso'),

    # PARTICIPACIONES
    path('listadoParticipaciones/', views.listado_participaciones, name='listado_participaciones'),
    path('nuevaParticipacion/', views.nueva_participacion, name='nueva_participacion'),
    path('editarParticipacion/<int:id>/', views.editar_participacion, name='editar_participacion'),
    path('eliminarParticipacion/<int:id>/', views.eliminar_participacion, name='eliminar_participacion'),

    # CERTIFICADO
    path('certificado/', views.certificado, name='certificado'),
    path('certificado-detalle/<int:id>/', views.detalle_certificado, name='detalle_certificado'),
]