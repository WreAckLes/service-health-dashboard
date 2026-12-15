from django.contrib import admin
from django.urls import path
from metrics import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('admin/', admin.site.urls),
    path('health/', views.health, name='health'),
    path('api/metrics/', views.metrics, name='metrics'),
    path('api/opportunities/', views.opportunities, name='opportunities'),
    path('api/ingestions/', views.ingestions, name='ingestions'),
    path('api/feed-health/', views.feed_health, name='feed-health'),
]
