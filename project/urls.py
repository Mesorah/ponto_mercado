from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('ponto.urls')),
    path('authors/', include('authors.urls')),
    path('admin/', admin.site.urls),
]
