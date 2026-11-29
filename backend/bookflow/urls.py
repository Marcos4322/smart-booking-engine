"""
URL configuration for bookflow project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls import include
from django.contrib import admin
from django.urls import path
# UD3.2e
from django.conf import settings
from django.conf.urls.static import static

# UD3.7b - Conexión de las URLs de la aplicación Core
urlpatterns = [
    path('admin/', admin.site.urls),
    # UD5.4 - URLs de autenticación de Django Allauth
    path('account/', include('allauth.urls')),

    path('', include('common.urls')),
    path('core/', include('core.urls')),
    path('billing/', include('billing.urls')),
    
    # UD5.2.b - Rutas de autenticación
    path('login/', include('login.urls')),
]

# UD3.2e        
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)