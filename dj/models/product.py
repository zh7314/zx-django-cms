from django.db import models
from models.BaseMode import BaseModel


class Product(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='产品id')
    product_cate_id = models.PositiveIntegerField(db_comment='产品分类ID')
    title = models.CharField(max_length=100, blank=True, null=True, db_comment='产品标题')
    short_title = models.CharField(max_length=100, blank=True, null=True, db_comment='产品短标题')
    content = models.TextField(blank=True, null=True, db_comment='产品内容')
    admin_id = models.PositiveIntegerField(db_comment='创建者ID')
    view_count = models.PositiveIntegerField(blank=True, null=True, db_comment='浏览数')
    is_show = models.PositiveIntegerField(db_comment='10是默认显示，20是不显示')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    url = models.CharField(max_length=200, blank=True, null=True, db_comment='产品外部URL')
    start_time = models.DateTimeField(blank=True, null=True, db_comment='开始时间')
    end_time = models.DateTimeField(blank=True, null=True, db_comment='结束时间')
    pic = models.CharField(max_length=200, blank=True, null=True, db_comment='产品首页大图文件')
    pics = models.TextField(blank=True, null=True, db_comment='产品多图文件集合')
    video_url = models.CharField(max_length=200, blank=True, null=True, db_comment='视频地址')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'product'
        db_table_comment = '产品表'
