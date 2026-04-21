from django.utils.deprecation import MiddlewareMixin

from utils.response import Response


# 全局异常处理中间件
class ExceptionHandle(MiddlewareMixin):
    def process_exception(self, request, exception):
        return Response.fail(exception)
