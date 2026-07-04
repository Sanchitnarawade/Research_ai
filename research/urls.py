from django.urls import path
from . import views

urlpatterns = [
    # -------------------------
    # UI PAGES
    # -------------------------
    path("", views.home, name="home"),
    path("settings/", views.settings_view, name="settings"),

    # -------------------------
    # API ENDPOINTS
    # -------------------------
    path("research/", views.research_api, name="research_api"),

    # -------------------------
    # FILE DOWNLOAD
    # -------------------------
    path("download/<str:filename>/", views.download_pdf, name="download_pdf"),
]