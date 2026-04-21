import time

from django.utils import timezone
from django.utils.deprecation import MiddlewareMixin

from models.admin import Admin
from services.common_service import CommonService
from utils.global_code import Global
from utils.response import Response
from utils.tools import input_param, is_empty


class AdminCheck(MiddlewareMixin):

    def process_request(self, request):
        try:
            token = request.META.get(Global.DJ_TOKEN_NAME, '').strip()
            if is_empty(token):
                token = input_param(request, Global.API_TOKEN, '')

            if is_empty(token):
                raise Exception('token not found')

            admin: Admin = Admin.objects.filter(token=token).first()
            if admin is None:
                raise Exception('用户不存在')

            # 当前时间（带时区）
            now = timezone.now()
            # 过期时间 = token_time + 有效秒数
            expire_time = admin.token_time + timezone.timedelta(seconds=Global.TOKEN_TIME)
            if now > expire_time:
                raise Exception("token过期，请重新登录")

            # 带参数到 request
            request.token = token
            request.admin_id = admin.id

            # 权限校验
            path = request.path

            # CommonService.permissionCheck(admin.id, path)
        except Exception as e:
            return Response.fail(e)

    # def process_response(self, request, response):
    #     return response
