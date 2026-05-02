from django.db import models
from models.BaseMode import BaseModel


class Seo(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=200, blank=True, null=True, db_comment='标题')
    keyword = models.TextField(blank=True, null=True, db_comment='关键词')
    description = models.TextField(blank=True, null=True, db_comment='描述')
    position = models.CharField(max_length=50, blank=True, null=True, db_comment='位置')
    is_show = models.PositiveIntegerField(db_comment='是否显示10是20不显示\t')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'seo'
        db_table_comment = 'seo设置'
