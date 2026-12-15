from django.contrib import admin
from django.urls import path
from metrics import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('admin/', admin.site.urls),
    path('health/', views.health, name='health'),
    path('api/metrics/', views.metrics, name='metrics'),
]
