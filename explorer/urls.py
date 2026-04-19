from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dep/<str:name>/<str:version>", views.dep_detail, name="dep_detail"),
    path("info", views.info, name="info"),
    path("health", views.health, name="health"),
    path("api/search", views.search_api, name="search_api"),
]
