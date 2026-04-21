from django.db import models
from models.BaseMode import BaseModel


class AdminLog(BaseModel):
    id = models.BigAutoField(primary_key=True)
    method = models.CharField(max_length=10, blank=True, null=True, db_comment='请求方式')
    url = models.CharField(max_length=500, blank=True, null=True, db_comment='请求url带参数')
    route_name = models.CharField(max_length=50, blank=True, null=True, db_comment='框架里定义的路由名称')
    path = models.CharField(max_length=500, blank=True, null=True, db_comment='请求url不带参数')
    request_ip = models.CharField(max_length=15, blank=True, null=True, db_comment='请求ip')
    data = models.TextField(blank=True, null=True, db_comment='请求参数')
    admin_id = models.BigIntegerField(db_comment='管理员ID')
    admin_name = models.CharField(max_length=20, blank=True, null=True, db_comment='管理员名称')
    route_desc = models.CharField(max_length=100, blank=True, null=True, db_comment='路由描述')

    class Meta:
        managed = False
        db_table = 'admin_log'
        db_table_comment = '管理员日志表'
