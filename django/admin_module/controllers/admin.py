from typing import Dict

from django.db import transaction
from django.http import HttpRequest
from django.utils.decorators import decorator_from_middleware

from admin_module.middlewares.admin_check import AdminCheck
from services.admin_service import AdminService
from utils.response import Response
from utils.tools import require_post_safe, input_param, parameter_check


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getList(request: HttpRequest):
    try:
        where: Dict = {}
        page = parameter_check(input_param(request, 'page', 1), 'int', 1)
        pageSize = parameter_check(input_param(request, 'pageSize', 10), 'int', 10)

        where['avatar'] = parameter_check(input_param(request, 'avatar', ''), 'string', '')
        where['email'] = parameter_check(input_param(request, 'email', ''), 'string', '')
        where['is_admin'] = parameter_check(input_param(request, 'avatar', 0), 'int', 0)
        where['login_ip'] = parameter_check(input_param(request, 'login_ip', ''), 'string', '')
        where['mobile'] = parameter_check(input_param(request, 'mobile', ''), 'string', '')
        where['real_name'] = parameter_check(input_param(request, 'real_name', ''), 'string', '')
        where['salt'] = parameter_check(input_param(request, 'salt', ''), 'string', '')
        where['sex'] = parameter_check(input_param(request, 'sex', 0), 'int', 0)
        where['name'] = parameter_check(input_param(request, 'name', ''), 'string', '')

        res = AdminService.getList(where, page, pageSize)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getAll(request: HttpRequest):
    try:
        where: Dict = {}

        where['avatar'] = parameter_check(input_param(request, 'avatar', ''), 'string', '')
        where['email'] = parameter_check(input_param(request, 'email', ''), 'string', '')
        where['is_admin'] = parameter_check(input_param(request, 'avatar', 0), 'int', 0)
        where['login_ip'] = parameter_check(input_param(request, 'login_ip', ''), 'string', '')
        where['mobile'] = parameter_check(input_param(request, 'mobile', ''), 'string', '')
        where['real_name'] = parameter_check(input_param(request, 'real_name', ''), 'string', '')
        where['salt'] = parameter_check(input_param(request, 'salt', ''), 'string', '')
        where['sex'] = parameter_check(input_param(request, 'sex', 0), 'int', 0)
        where['name'] = parameter_check(input_param(request, 'name', ''), 'string', '')

        res = AdminService.getAll(where)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getOne(request: HttpRequest):
    try:
        where: Dict = {}

        where['id'] = parameter_check(input_param(request, 'id', 0), 'int', 0)

        res = AdminService.getOne(where['id'])

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def add(request: HttpRequest):
    try:
        with transaction.atomic():
            where: Dict = {}
            # 严格按照你要求的格式：parameter_check + input_param
            where['admin_group_ids'] = parameter_check(input_param(request, 'admin_group_ids', ''), 'string', '')
            where['avatar'] = parameter_check(input_param(request, 'avatar', ''), 'string', '')
            where['email'] = parameter_check(input_param(request, 'email', ''), 'string', '')
            where['is_admin'] = parameter_check(input_param(request, 'is_admin', 0), 'int', 0)
            where['login_ip'] = parameter_check(input_param(request, 'login_ip', ''), 'string', '')
            where['mobile'] = parameter_check(input_param(request, 'mobile', ''), 'string', '')
            where['name'] = parameter_check(input_param(request, 'name', ''), 'string', '')
            where['password'] = parameter_check(input_param(request, 'password', ''), 'string', '')
            where['real_name'] = parameter_check(input_param(request, 'real_name', ''), 'string', '')
            where['salt'] = parameter_check(input_param(request, 'salt', ''), 'string', '')
            where['sex'] = parameter_check(input_param(request, 'sex', 0), 'int', 0)
            where['sort'] = parameter_check(input_param(request, 'sort', 0), 'int', 0)
            where['status'] = parameter_check(input_param(request, 'status', 0), 'int', 0)

            res = AdminService.add(where)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def save(request: HttpRequest):
    try:
        with transaction.atomic():
            where: Dict = {}
            # 严格按照你要求的格式：parameter_check + input_param
            where['admin_group_ids'] = parameter_check(input_param(request, 'admin_group_ids', ''), 'string', '')
            where['avatar'] = parameter_check(input_param(request, 'avatar', ''), 'string', '')
            where['email'] = parameter_check(input_param(request, 'email', ''), 'string', '')
            where['is_admin'] = parameter_check(input_param(request, 'is_admin', 0), 'int', 0)
            where['login_ip'] = parameter_check(input_param(request, 'login_ip', ''), 'string', '')
            where['mobile'] = parameter_check(input_param(request, 'mobile', ''), 'string', '')
            where['name'] = parameter_check(input_param(request, 'name', ''), 'string', '')
            where['password'] = parameter_check(input_param(request, 'password', ''), 'string', '')
            where['real_name'] = parameter_check(input_param(request, 'real_name', ''), 'string', '')
            where['salt'] = parameter_check(input_param(request, 'salt', ''), 'string', '')
            where['sex'] = parameter_check(input_param(request, 'sex', 0), 'int', 0)
            where['sort'] = parameter_check(input_param(request, 'sort', 0), 'int', 0)
            where['status'] = parameter_check(input_param(request, 'status', 0), 'int', 0)
            where['id'] = parameter_check(input_param(request, 'id', 0), 'int', 0)

            res = AdminService.save(where)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def delete(request: HttpRequest):
    try:
        where: Dict = {}

        where['id'] = parameter_check(input_param(request, 'id', 0), 'int', 0)

        res = AdminService.delete(where['id'])

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)
