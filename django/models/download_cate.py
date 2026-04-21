from django.db import models
from models.BaseMode import BaseModel

class DownloadCate(BaseModel):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=50, blank=True, null=True, db_comment='分类名称')
    is_show = models.IntegerField(db_comment='是否显示10显示20不显示\t')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    pic = models.CharField(max_length=200, blank=True, null=True, db_comment='分类图片地址')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')
    parent_id = models.BigIntegerField(db_comment='父级id')

    class Meta:
        managed = False
        db_table = 'download_cate'
