import os
import time
from typing import Dict

from django.core.files.uploadedfile import UploadedFile

from core import settings
from core.settings import UPLOAD_URL
from models.admin import Admin
from services.common_service import CommonService
from utils.global_code import Global
from utils.tools import md5, get_token, is_empty, pp, p
from django.utils import timezone


class LoginService:

    @staticmethod
    def login(username: str, password: str):

        admin: Admin = Admin.objects.filter(name=username).first()
        if admin is None:
            raise Exception('用户不存在')

        if md5(md5(password + admin.salt)) != admin.password:
            raise Exception('密码错误')

        token = get_token()

        admin.token_time = timezone.now().strftime("%Y-%m-%d %H:%M:%S")
        admin.token = token
        admin.save()

        # 最终返回的数据
        data = {}

        data['token'] = token
        data['userInfo'] = {}
        # 空字符串
        data['userInfo']['dashboard'] = ''
        # 数组：["SA", "admin", "Auditor"]
        data['userInfo']['role'] = ["SA", "admin", "Auditor"]
        # 用户ID
        data['userInfo']['userId'] = admin.id
        # 头像完整 URL：等价 PHP URL::to($admin->avatar)
        data['userInfo']['avatar'] = f"{admin.avatar}"
        # 用户名
        data['userInfo']['userName'] = admin.real_name
        # 常量（对应 PHP GlobalCode::TOKEN_TIME）
        data['tokenTime'] = Global.TOKEN_TIME
        data['tokenKey'] = Global.API_TOKEN

        return data

    @staticmethod
    def logout(token: str):
        admin: Admin = Admin.objects.filter(token=token).first()
        if admin is None:
            raise Exception('用户不存在')

        admin.token = ''
        return admin.save()

    @staticmethod
    def getInfo(admin_id: int = 0):
        if is_empty(admin_id):
            raise Exception('id参数缺失')

        admin: Admin = Admin.objects.filter(id=admin_id).first()
        if admin is None:
            raise Exception('用户不存在')

        data = {}
        data['name'] = admin.real_name
        data['avatar'] = admin.avatar
        data['introduction'] = 'admin'
        data['roles'] = ['admin']

        return data

    @staticmethod
    def getMenu(admin_id: int = 0):
        if is_empty(admin_id):
            raise Exception('id参数缺失')

        admin: Admin = Admin.objects.filter(id=admin_id).first()
        if admin is None:
            raise Exception('用户不存在')

        data = {}
        data['dashboardGrid'] = ["welcome", "ver", "time", "progress", "echarts", "about"]
        data['permissions'] = ["list.add", "list.edit", "list.delete", "user.add", "user.edit", "user.delete"]

        data['menu'] = CommonService.getMenu(admin_id, admin.is_admin)
        # p(data)
        data['menu'] = CommonService.orderedArray(data['menu'])

        return data

    @staticmethod
    def getVersion():
        return '1.6.9'

    @staticmethod
    def changePwd(where: Dict = None):

        # 1. 校验参数必填
        if is_empty(where.get('admin_id')):
            raise Exception('用户id不能为空')

        if is_empty(where.get('userPassword')):
            raise Exception('用户密码不能为空')

        if is_empty(where.get('newPassword')):
            raise Exception('用户新密码不能为空')

        if is_empty(where.get('confirmNewPassword')):
            raise Exception('用户新确认密码不能为空')

        # 2. 查询用户
        admin = Admin.objects.get(id=where['admin_id'])
        if is_empty(admin):
            raise Exception('该用户不存在')

        # 3. 验证旧密码（和 PHP 完全一致：md5(md5(密码 + salt))）
        input_pwd = md5(md5(f"{where['userPassword']}{admin.salt}"))

        if input_pwd != str(admin.password):
            raise Exception('用户密码错误')

        # 4. 两次新密码是否一致
        if where['newPassword'] != where['confirmNewPassword']:
            raise Exception('新密码不一样')

        # 5. 加密新密码（和 PHP 规则一致）
        new_pwd = md5(md5(f"{where['newPassword']}{admin.salt}"))

        admin.password = new_pwd
        admin.save()

        return True
