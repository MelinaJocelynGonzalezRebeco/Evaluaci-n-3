from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from contacts.api import ContactViewSet, TagViewSet

router = DefaultRouter()
router.register(r"contacts", ContactViewSet, basename="contact")
router.register(r"tags", TagViewSet, basename="tag")

urlpatterns = [
    path("admin/", admin.site.urls),
    # Sitio web HTML ya existente
    path("", include("contacts.urls")),
    # API REST
    path("api/", include(router.urls)),
    # JWT
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path(
        "api/auth/token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),
]
