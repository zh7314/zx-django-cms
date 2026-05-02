from django.db import models
from models.BaseMode import BaseModel


class RequestLog(BaseModel):
    id = models.BigAutoField(primary_key=True)
    method = models.CharField(max_length=10, blank=True, null=True, db_comment='请求方式')
    ip = models.CharField(max_length=15, blank=True, null=True, db_comment='请求ip')
    url = models.CharField(max_length=500, blank=True, null=True, db_comment='请求url')
    params = models.TextField(blank=True, null=True, db_comment='请求参数')
    header = models.TextField(blank=True, null=True, db_comment='请求header')
    data = models.TextField(blank=True, null=True, db_comment='返回的数据 不包含data')
    return_at = models.DateTimeField(blank=True, null=True, db_comment='返回结果的时间')

    class Meta:
        managed = False
        db_table = 'request_log'
        db_table_comment = '请求日志表'
