from django.urls import path

from web_module.controllers import index

urlpatterns = [
    path("", index.index, name="index"),
]
