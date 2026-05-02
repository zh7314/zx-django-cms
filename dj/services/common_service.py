import os
from copy import deepcopy
from datetime import datetime
from typing import List, Dict, Optional

from django.core.files.uploadedfile import UploadedFile

from core import settings
from models.admin import Admin
from models.admin_group import AdminGroup
from models.admin_permission import AdminPermission
from models.banner_cate import BannerCate
from models.download_cate import DownloadCate
from models.news_cate import NewsCate
from models.product_cate import ProductCate
from models.video_cate import VideoCate
from utils.global_code import Global
from utils.tools import md5, get_token, is_empty, uniqid
from django.utils import timezone


class CommonService:

    @staticmethod
    def permissionCheck(admin_id: int, request_url: str):
        return None

    @staticmethod
    def getMenu(admin_id: int = 0, is_admin: int = 10):

        if is_empty(admin_id):
            raise Exception('id参数缺失')

        fields = ['id', 'parent_id', 'name', 'path', 'icon', 'is_menu', 'component', 'hidden']
        permissions = AdminPermission.objects.filter(is_menu=10).order_by('sort', 'id').values(*fields)  # 只查询指定字段

        if permissions.count() == 0:
            return []

        menu = CommonService.tree_menu(permissions)

        if is_admin == 10:
            return menu
        else:
            return CommonService.filterMenu(menu, admin_id)

    @staticmethod
    def filterMenu(menu: List[Dict] = None, admin_id: int = 0) -> Optional[List[Dict]]:
        """
        未验证
        过滤菜单，只支持3层，根据用户权限筛选
        对应 PHP：filterMenu
        """
        if menu is None:
            menu = []

        # 获取当前用户权限ID集合
        permission_ids = CommonService.get_current_admin_permission(admin_id)
        if not permission_ids:
            return []

        # 第一层遍历
        for item in menu:
            children = item.get('children', [])
            if not children:
                continue

            # 第二层遍历
            new_second_children = []
            for second_item in children:
                # 权限判断：不在权限内 且 没有子菜单 → 过滤掉
                if second_item['id'] not in permission_ids and not second_item.get('children'):
                    continue

                new_second_children.append(second_item)

            # 重新赋值过滤后的子菜单
            item['children'] = new_second_children

        # 过滤掉空的一级菜单
        final_menu = [item for item in menu if item.get('children')]
        return final_menu

    @staticmethod
    def get_current_admin_permission(admin_id: int = 0, father: bool = True) -> List[int]:
        """
        获取当前用户的权限ID集合数组
        对应 PHP：getCurrentAdminPermission
        """
        # 1. 获取管理员分组
        try:
            admin = Admin.objects.get(id=admin_id)
        except Admin.DoesNotExist:
            return []

        group_ids = admin.admin_group_ids
        if not group_ids:
            return []

        # 2. 获取权限组的权限ID
        groups = AdminGroup.objects.filter(id__in=group_ids)
        if not groups.exists():
            raise Exception("系统权限组设置有问题")

        # 3. 合并所有权限ID
        permission_ids = []
        for group in groups:
            pids = group.permission_ids
            if pids:
                permission_ids.extend(pids)

        # 去重
        ids_unique = list(set(permission_ids))
        if not ids_unique:
            raise Exception("未获得权限数据")

        # 4. 查询权限表，获取 parent_id / id
        permissions = AdminPermission.objects.filter(
            id__in=ids_unique
        ).values('id', 'parent_id')

        # 5. 组装返回
        res = []
        for item in permissions:
            if father:
                res.append(item['parent_id'])
            else:
                res.append(item['id'])

        # 去重返回
        return list(set(res))

    @staticmethod
    def orderedArray(arr: List[Dict] = None):

        if arr is None:
            arr = []

        # 深拷贝，避免修改原始数据（PHP 里也是引用修改）
        data = deepcopy(arr)

        # 第一层

        for item in data:
            # 处理当前节点 meta
            item['meta'] = {
                'title': item.get('name', ''),
                'icon': item.get('icon', ''),
                'hidden': item.get('hidden') == 20
            }

            # 第二层 children
            if 'children' in item and isinstance(item['children'], list):
                for child in item['children']:
                    child['meta'] = {
                        'title': child.get('name', ''),
                        'icon': child.get('icon', ''),
                        'hidden': child.get('hidden') == 20
                    }

                    # 第三层 children
                    if 'children' in child and isinstance(child['children'], list):
                        for grandchild in child['children']:
                            grandchild['meta'] = {
                                'title': grandchild.get('name', ''),
                                'icon': grandchild.get('icon', ''),
                                'hidden': grandchild.get('hidden') == 20
                            }
                        # 重置索引 array_values
                        child['children'] = list(child['children'])

                # 重置索引
                item['children'] = list(item['children'])

        # 最终重置索引
        return list(data)

    # 1. 生成无限级树形菜单（对应 treeMenu）
    @staticmethod
    def tree_menu(arr: List[Dict] = None, parent: int = 0, parent_key: str = 'parent_id'):
        tree = []
        if not arr:
            return tree

        for v in arr:
            if v.get(parent_key) == parent:
                # 递归找子节点
                children = CommonService.tree_menu(arr, v['id'], parent_key)
                if children:
                    v['children'] = children
                # 加入树
                tree.append(v)
        return tree

    # 2. 生成下拉框树形数据（对应 pullTree）
    @staticmethod
    def pull_tree(arr: List[Dict] = None, parent: int = 0, parent_key: str = 'parent_id', level: int = 0,
                  name_key: str = 'name') -> List[Dict]:
        # 静态变量等价：使用嵌套函数 + 列表引用
        pull_tree_list = []

        def _recursive(items, p, lvl):
            for v in items:
                if v.get(parent_key) == p:
                    # 拼接层级前缀 ++++
                    v['label'] = '++++' * lvl + v[name_key]
                    pull_tree_list.append(v)
                    # 递归下级
                    _recursive(items, v['id'], lvl + 1)

        if arr:
            _recursive(arr, parent, level)
        return pull_tree_list

    @staticmethod
    def uploadPic(file: UploadedFile | None, acceptExt: List[str], fileType: str = 'image'):
        """
        fileType 图片类型检测后面在加
        """
        if is_empty(file):
            raise Exception('上传文件不存在')

        ext = CommonService.get_upload_file_name(file)
        if ext not in acceptExt:
            raise Exception('文件名后缀不允许')

        # 创建上传目录
        upload_dir = settings.UPLOAD_URL + '/' + datetime.now().strftime("%Y%m%d") + '/'
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)

        # 生成不重复文件名
        file_name = get_token() + '.' + ext
        save_path = os.path.join(upload_dir, file_name)

        # 写入文件
        with open(save_path, 'wb') as f:
            for chunk in file.chunks():
                f.write(chunk)

        # 返回可访问的 URL
        file_url = upload_dir + file_name

        return {'id': uniqid(), 'src': file_url, 'fileName': file_name}

    @staticmethod
    def get_upload_file_name(file: UploadedFile):
        name = file.name
        if '.' in name:
            return name.split('.')[-1].lower()
        else:
            return name

    @staticmethod
    def getGroupTree():
        group = AdminGroup.objects.order_by('sort', 'id').values()
        if is_empty(group):
            return []

        return CommonService.tree_menu(group)

    @staticmethod
    def getMenuTree():
        permission = AdminPermission.objects.order_by('sort', 'id').values()
        if is_empty(permission):
            return []

        return CommonService.tree_menu(permission)

    @staticmethod
    def getDownloadCateTree():
        cate = DownloadCate.objects.order_by('sort', 'id').values()
        if is_empty(cate):
            return []

        return CommonService.tree_menu(cate)

    @staticmethod
    def getNewsCateTree():
        cate = NewsCate.objects.order_by('sort', 'id').values()
        if is_empty(cate):
            return []

        return CommonService.tree_menu(cate)

    @staticmethod
    def getProductCateTree():
        cate = ProductCate.objects.order_by('sort', 'id').values()
        if is_empty(cate):
            return []

        return CommonService.tree_menu(cate)

    @staticmethod
    def getVideoCateTree():
        cate = VideoCate.objects.order_by('sort', 'id').values()
        if is_empty(cate):
            return []

        return CommonService.tree_menu(cate)

    @staticmethod
    def getBannerCateTree():
        cate = BannerCate.objects.order_by('sort', 'id').values()
        if is_empty(cate):
            return []

        return CommonService.tree_menu(cate)
