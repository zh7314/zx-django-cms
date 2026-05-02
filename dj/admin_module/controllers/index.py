from typing import Dict

from django.core.files.uploadedfile import UploadedFile
from django.http import HttpResponse, HttpRequest, JsonResponse
from django.utils.decorators import decorator_from_middleware, method_decorator
from django.views.decorators.http import require_GET, require_POST, require_http_methods

from admin_module.forms.login_form import LoginForm
from admin_module.middlewares.admin_check import AdminCheck
from services.common_service import CommonService
from services.login_service import LoginService
from utils.response import Response
from utils.tools import input_param, get_input_json, format_form_errors, require_post_safe, p


@require_GET
def index(request: HttpRequest) -> HttpResponse:
    return HttpResponse("企业cms管理系统后台")


@require_post_safe
def login(request: HttpRequest) -> JsonResponse:
    try:
        data = get_input_json(request)

        form = LoginForm(data)
        if not form.is_valid():
            raise Exception(format_form_errors(form))

        username = form.cleaned_data['username']
        password = form.cleaned_data['password']

        res = LoginService.login(username, password)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def logout(request: HttpRequest):
    try:
        token = request.token

        res = LoginService.logout(token)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getInfo(request: HttpRequest):
    try:
        admin_id = request.admin_id

        res = LoginService.getInfo(admin_id)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getMenu(request: HttpRequest):
    try:
        admin_id = request.admin_id

        res = LoginService.getMenu(admin_id)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getVersion(request: HttpRequest):
    try:

        res = LoginService.getVersion()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def uploadPic(request: HttpRequest):
    try:
        file: UploadedFile | None = request.FILES.get('file')
        res = CommonService.uploadPic(file, ['jpg', 'jpeg', 'png', 'mbp', 'gif'])

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def uploadFile(request: HttpRequest):
    try:
        file: UploadedFile | None = request.FILES.get('file')
        res = CommonService.uploadPic(file,
                                      ['xls', 'xlsx', 'pdf', 'xls', 'xlsx', 'doc', 'docx', 'ppt', 'zip', 'pptx', 'mp4',
                                       'flv'])

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def changePwd(request: HttpRequest):
    try:

        where: Dict = {}
        where['admin_id'] = request.admin_id

        where['userPassword'] = input_param(request, 'userPassword', '')
        where['newPassword'] = input_param(request, 'newPassword', '')
        where['confirmNewPassword'] = input_param(request, 'confirmNewPassword', '')
        # p(where)

        res = LoginService.changePwd(where)

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getGroupTree(request: HttpRequest):
    try:

        res = CommonService.getGroupTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getMenuTree(request: HttpRequest):
    try:

        res = CommonService.getMenuTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getDownloadCateTree(request: HttpRequest):
    try:

        res = CommonService.getDownloadCateTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getNewsCateTree(request: HttpRequest):
    try:

        res = CommonService.getNewsCateTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getProductCateTree(request: HttpRequest):
    try:

        res = CommonService.getProductCateTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getVideoCateTree(request: HttpRequest):
    try:

        res = CommonService.getVideoCateTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)


@require_post_safe
@decorator_from_middleware(AdminCheck)
def getBannerCateTree(request: HttpRequest):
    try:

        res = CommonService.getBannerCateTree()

        return Response.success(res)
    except Exception as e:
        return Response.fail(e)
