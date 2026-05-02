from django.db import models
from models.BaseMode import BaseModel

class AdminPermission(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='ID')
    parent_id = models.PositiveBigIntegerField(db_comment='父ID 0是顶级')
    name = models.CharField(max_length=50, blank=True, null=True, db_comment='控制名称')
    path = models.CharField(max_length=100, blank=True, null=True, db_comment='控制器URL')
    component = models.CharField(max_length=100, blank=True, null=True, db_comment='vue前台页面')
    is_menu = models.PositiveIntegerField(db_comment='作为菜单显示,10是,20不是')
    icon = models.CharField(max_length=50, blank=True, null=True, db_comment='小图标名称')
    sort = models.PositiveIntegerField(blank=True, null=True, db_comment='排序越小越往前')
    hidden = models.PositiveIntegerField(db_comment='10显示20不显示')

    class Meta:
        managed = False
        db_table = 'admin_permission'
        db_table_comment = '管理员权限表'
