import traceback
from typing import Iterable
from django.db.models import Model, QuerySet
from django.forms import model_to_dict
from django.http import HttpResponse, JsonResponse

from core import settings
from utils.global_code import Global
from utils.global_msg import GlobalMsg


class Response:
    @staticmethod
    def __base_response(data: object = None, code: int = Global.SUCCESS, message: str = '') -> JsonResponse:

        # SAFE_ITERABLES = (list, tuple, set, QuerySet)
        # 1. 如果是 Django 模型对象 → 转字典
        if isinstance(data, Model):
            data = model_to_dict(data)
        # 2. 如果是可迭代对象（排除字符串、字节、dict）→ 转列表
        elif isinstance(data, Iterable) and not isinstance(data, (str, bytes, dict)):
            data = list(data)
        elif isinstance(data, bytes):
            # 特殊处理
            data = data.decode("utf-8", errors="replace")

        # 返回 JSON
        return JsonResponse({
            Global.CODE: code,
            Global.DATA: data,
            Global.MESSAGE: message
        })

    @staticmethod
    def success(data: object, message: str = GlobalMsg.SUCCESS, code: int = Global.SUCCESS) -> JsonResponse:
        return Response.__base_response(data, code, message)

    @staticmethod
    def fail(e: Exception, code: int = Global.FAIL) -> JsonResponse:
        # if settings.DEBUG:
        #     err_msg = traceback.format_exc()
        #     return Response.__base_response(None, code, str(err_msg))
        # else:
        return Response.__base_response(None, code, str(e))

    @staticmethod
    def grant(e: Exception, code: int = Global.GRANT) -> JsonResponse:
        if settings.DEBUG:
            err_msg = traceback.format_exc()
            return Response.__base_response(None, code, str(err_msg))
        else:
            return Response.__base_response(None, code, str(e))
