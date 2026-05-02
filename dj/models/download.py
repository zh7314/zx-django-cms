from django.db import models
from models.BaseMode import BaseModel

class Download(BaseModel):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100, blank=True, null=True, db_comment='文件名称')
    introduction = models.TextField(blank=True, null=True, db_comment='文件简介')
    url = models.CharField(max_length=200, blank=True, null=True, db_comment='连接地址')
    is_local = models.IntegerField(db_comment='上传到本地服务器10是，20是外部地址\t')
    admin_id = models.BigIntegerField(db_comment='管理员ID')
    is_show = models.PositiveIntegerField(db_comment='是否显示10是20不显示')
    sort = models.PositiveIntegerField(blank=True, null=True, db_comment='排序越小越往前')
    path = models.CharField(max_length=200, blank=True, null=True, db_comment='文件路径url')
    download_cate_id = models.BigIntegerField(db_comment='分类id')
    pic = models.CharField(max_length=200, blank=True, null=True, db_comment='封面图url')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'download'
        db_table_comment = '文件下载表'
