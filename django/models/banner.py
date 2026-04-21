from django.db import models
from models.BaseMode import BaseModel

class Banner(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='bannerID')
    banner_cate_id = models.BigIntegerField(db_comment='分类id')
    name = models.CharField(max_length=200, db_comment='banner名称')
    admin_id = models.PositiveBigIntegerField(blank=True, null=True, db_comment='创建ID')
    url = models.CharField(max_length=200, db_comment='跳转链接')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    start_time = models.DateTimeField(blank=True, null=True, db_comment='开始时间')
    end_time = models.DateTimeField(blank=True, null=True, db_comment='结束时间')
    pic_path = models.CharField(max_length=200, blank=True, null=True, db_comment='图片地址')
    video_path = models.CharField(max_length=200, blank=True, null=True, db_comment='视频地址')
    platform = models.CharField(max_length=10, blank=True, null=True, db_comment='平台类型')
    lang = models.CharField(max_length=10, blank=True, null=True, db_comment='语言类型默认')

    class Meta:
        managed = False
        db_table = 'banner'
        db_table_comment = 'banner表'
