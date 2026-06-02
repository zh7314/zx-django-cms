from typing import Dict

from core import settings
from models.admin import Admin
from utils.global_code import Global
from utils.global_msg import GlobalMsg
from utils.tools import md5, get_token
from django.utils import timezone


class AdminService:

    @staticmethod
    def getList(where: Dict = None, page: int = 1, pageSize: int = 10):
        # 1. 初始化查询
        admin = Admin.objects.all()

        # 2. 动态条件
        if where.get('avatar'):
            admin = admin.filter(avatar=where['avatar'])
        if where.get('email'):
            admin = admin.filter(email=where['email'])
        if where.get('is_admin'):
            admin = admin.filter(is_admin=where['is_admin'])
        if where.get('login_ip'):
            admin = admin.filter(login_ip=where['login_ip'])
        if where.get('mobile'):
            admin = admin.filter(mobile=where['mobile'])
        if where.get('name'):
            admin = admin.filter(name=where['name'])
        if where.get('password'):
            admin = admin.filter(password=where['password'])
        if where.get('real_name'):
            admin = admin.filter(real_name=where['real_name'])
        if where.get('salt'):
            admin = admin.filter(salt=where['salt'])
        if where.get('sex'):
            admin = admin.filter(sex=where['sex'])
        if where.get('sort'):
            admin = admin.filter(sort=where['sort'])
        if where.get('status'):
            admin = admin.filter(status=where['status'])

        # 3. 先排序 ✅ 必须在切片之前
        admin = admin.order_by('-id')

        # 4. 统计总数
        count = admin.count()

        # 5. 后分页 ✅
        if page > 0 and pageSize > 0:
            offset = (page - 1) * pageSize
            admin = admin[offset: offset + pageSize]

        # 6. 转列表
        data = list(admin.values())

        return {'count': count, 'list': data}

    @staticmethod
    def getAll(where: Dict = None):
        # 初始化查询（变量名改成 admin）
        admin = Admin.objects.all()

        # 动态拼接条件
        if where.get('avatar'):
            admin = admin.filter(avatar=where['avatar'])
        if where.get('email'):
            admin = admin.filter(email=where['email'])
        if where.get('is_admin'):
            admin = admin.filter(is_admin=where['is_admin'])
        if where.get('login_ip'):
            admin = admin.filter(login_ip=where['login_ip'])
        if where.get('mobile'):
            admin = admin.filter(mobile=where['mobile'])
        if where.get('name'):
            admin = admin.filter(name=where['name'])
        if where.get('password'):
            admin = admin.filter(password=where['password'])
        if where.get('real_name'):
            admin = admin.filter(real_name=where['real_name'])
        if where.get('salt'):
            admin = admin.filter(salt=where['salt'])
        if where.get('sex'):
            admin = admin.filter(sex=where['sex'])
        if where.get('sort'):
            admin = admin.filter(sort=where['sort'])
        if where.get('status'):
            admin = admin.filter(status=where['status'])

        # 排序 + 获取数据 + 转数组
        return admin.order_by('-id').values()

    @staticmethod
    def getOne(id: int = 0):
        return Admin.objects.filter(id=id).first()

    @staticmethod
    def add(where: Dict = None):
        # 新增不能传 id
        if where.get('id'):
            raise Exception(GlobalMsg.ADD_ID)

        # 新建 admin 对象
        admin = Admin()

        # 按照你要的风格赋值
        if where.get('admin_group_ids'):
            admin.admin_group_ids = where['admin_group_ids']

        if where.get('avatar'):
            admin.avatar = where['avatar']

        if where.get('email'):
            admin.email = where['email']

        if where.get('is_admin'):
            admin.is_admin = where['is_admin']

        if where.get('login_ip'):
            admin.login_ip = where['login_ip']

        if where.get('mobile'):
            admin.mobile = where['mobile']

        if where.get('name'):
            admin.name = where['name']

        if where.get('password'):
            # 双重 md5 加密，和 PHP 一致
            admin.password = md5(md5(where['password']))

        if where.get('real_name'):
            admin.real_name = where['real_name']

        if where.get('salt'):
            admin.salt = where['salt']

        if where.get('sex'):
            admin.sex = where['sex']

        if where.get('sort'):
            admin.sort = where['sort']

        if where.get('status'):
            admin.status = where['status']

        # 保存
        res = admin.save()
        if res == False:
            raise Exception(GlobalMsg.SAVE_FAIL)

        return True

    @staticmethod
    def save(where: Dict = None):
        # 1. 判断 ID 不能为空
        if not where.get('id'):
            raise Exception(GlobalMsg.SAVE_NO_ID)

        # 2. 查询用户是否存在
        admin = Admin.objects.filter(id=where['id']).first()
        if not admin:
            raise Exception(GlobalMsg.SAVE_HAS_NO)

        # 3. 赋值（按照你要的 if where.get(...) 格式）
        if where.get('admin_group_ids'):
            admin.admin_group_ids = where['admin_group_ids']

        if where.get('avatar'):
            admin.avatar = where['avatar']

        if where.get('email'):
            admin.email = where['email']

        if where.get('is_admin'):
            admin.is_admin = where['is_admin']

        if where.get('login_ip'):
            admin.login_ip = where['login_ip']

        if where.get('mobile'):
            admin.mobile = where['mobile']

        if where.get('name'):
            admin.name = where['name']

        # 密码：不为空才更新（和 PHP !empty 一致）
        if where.get('password'):
            admin.password = md5(md5(where['password']))

        if where.get('real_name'):
            admin.real_name = where['real_name']

        if where.get('salt'):
            admin.salt = where['salt']

        if where.get('sex'):
            admin.sex = where['sex']

        if where.get('sort'):
            admin.sort = where['sort']

        if where.get('status'):
            admin.status = where['status']

        # 4. 保存（事务）
        res = admin.save()
        if res == False:
            raise Exception(GlobalMsg.SAVE_FAIL)

        return True

    @staticmethod
    def delete(id: int = 0):
        admin = Admin.objects.filter(id=id).first()

        # 2. 判断是否存在
        if not admin:
            raise Exception(GlobalMsg.DEL_HAS_NO)

        # 3. 执行删除（事务）
        res = admin.delete()
        if res == False:
            raise Exception(GlobalMsg.SAVE_FAIL)

        return True
