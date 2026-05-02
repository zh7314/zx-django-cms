from django.urls import path

from open_module.controllers import index

urlpatterns = [
    path("", index.index, name="index"),
]
