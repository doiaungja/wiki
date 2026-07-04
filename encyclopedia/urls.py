from django.urls import path, re_path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("search", views.search, name="search"),
    path("create", views.create, name="create"),
    path("random", views.random_entry, name="random"),
    re_path(r"^wiki/(?P<title>[^/]+)/edit/?$", views.edit, name="edit"),
    re_path(r"^wiki/(?P<title>[^/]+)/?$", views.entry, name="entry")
]
