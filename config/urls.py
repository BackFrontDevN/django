"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from django.urls import re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


schema_view = get_schema_view(
    openapi.Info(
        title="Exam API",
        default_version='v1',
        description="API for branches, processes and deals",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

from django.shortcuts import redirect


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('api.urls')),
    re_path(r'^api/v1/swagger(?P<format>\\.json|\\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('api/v1/swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/v1/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('api/branches/', lambda request: redirect('/api/v1/branches/')),
    path('api/branches/<int:pk>/', lambda request, pk: redirect(f'/api/v1/branches/{pk}/')),
    path('api/processes/', lambda request: redirect('/api/v1/processes/')),
    path('api/processes/<int:pk>/', lambda request, pk: redirect(f'/api/v1/processes/{pk}/')),
    path('api/deals/', lambda request: redirect('/api/v1/deals/')),
    path('api/deals/<int:pk>/', lambda request, pk: redirect(f'/api/v1/deals/{pk}/')),
    path('api/swagger/', lambda request: redirect('/api/v1/swagger/')),
    path('api/redoc/', lambda request: redirect('/api/v1/redoc/')),
]
