from django.db import models
from django.utils import timezone

from models.BaseMode import BaseModel


class Admin(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='用户ID')
    name = models.CharField(unique=True, max_length=50, blank=True, null=True, db_comment='系统管理用户名')
    password = models.CharField(max_length=32, blank=True, null=True, db_comment='密码')
    salt = models.CharField(max_length=4, blank=True, null=True, db_comment='加密盐')
    sex = models.PositiveIntegerField(db_comment='10保密20男30女')
    email = models.CharField(max_length=50, blank=True, null=True, db_comment='邮件')
    mobile = models.CharField(max_length=11, blank=True, null=True, db_comment='手机号码')
    login_ip = models.CharField(max_length=15, blank=True, null=True, db_comment='登陆IP')
    status = models.PositiveIntegerField(db_comment='用户状态10是默认正常 20是禁止登陆')
    avatar = models.CharField(max_length=100, blank=True, null=True, db_comment='用户头像')
    real_name = models.CharField(max_length=20, blank=True, null=True, db_comment='真是姓名')
    token_time = models.DateTimeField(blank=True, null=True, db_comment='登陆token时间')
    admin_group_ids = models.TextField(blank=True, null=True, db_comment='用户权限组ID集合')
    is_admin = models.PositiveIntegerField(db_comment='是否管理员 10是，99不是')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    token = models.CharField(max_length=32, blank=True, null=True, db_comment='token')

    class Meta:
        managed = False
        db_table = 'admin'
        db_table_comment = '管理员表'
