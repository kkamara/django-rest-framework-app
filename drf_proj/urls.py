from django.contrib import admin
from django.urls import path, include
from .views import TestView

app_name = "drf_proj"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path("", TestView.as_view(), name="test-view"),
]
