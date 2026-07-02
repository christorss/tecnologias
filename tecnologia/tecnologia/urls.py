from django.contrib import admin
from django.urls import path, include
from tecnicos import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # LOGIN
    path('', views.login_view, name='login'),
    path('inicio/', views.inicio, name='inicio'),

    # APP
    path('', include('tecnicos.urls')),
]