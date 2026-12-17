
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('login')),

    path('admin/', admin.site.urls),

    # Lab 05
    path('', include('accounts.urls')),

    # Lab 06
    path('', include('internships.urls')),

    # DRF Browsable API login
    path('api-auth/', include('rest_framework.urls')),
]
