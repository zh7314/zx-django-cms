from django.db import models
from models.BaseMode import BaseModel

class JobOffers(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='ID')
    title = models.CharField(max_length=100, db_comment='招聘工种')
    url = models.CharField(max_length=200, blank=True, null=True, db_comment='招聘链接URL')
    content = models.TextField(blank=True, null=True, db_comment='招聘内容')
    is_show = models.PositiveIntegerField(db_comment='10是显示，20是不显示')
    sort = models.PositiveIntegerField(db_comment='排序')
    salary_range = models.CharField(max_length=100, blank=True, null=True, db_comment='薪资范围')
    place = models.CharField(max_length=50, blank=True, null=True, db_comment='工作地点')
    number = models.CharField(max_length=50, blank=True, null=True, db_comment='招聘人数')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'job_offers'
        db_table_comment = '工作表'
