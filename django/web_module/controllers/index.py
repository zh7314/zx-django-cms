from datetime import datetime

from django.http import HttpResponse
from django.shortcuts import render
from django.utils.decorators import decorator_from_middleware
from django.views.decorators.http import require_GET

from models.admin import Admin
from utils.response import Response

from admin_module.middlewares import admin_check


@require_GET
def index(request):
    return render(request, 'index.html')
