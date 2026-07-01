from django.contrib import admin
from django.urls import path, include
from .views import TestView, TestViewId
from rest_framework.authtoken.views import obtain_auth_token

app_name = "drf_proj"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
    path("api-token-auth/", obtain_auth_token, name="api_token_auth"),
    path("", TestView.as_view(), name="test_view"),
    path("<int:student_id>/", TestViewId.as_view(), name="test_view_id"),
]
