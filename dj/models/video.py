from django.db import models
from models.BaseMode import BaseModel


class Video(BaseModel):
    id = models.BigAutoField(primary_key=True)
    video_cate_id = models.PositiveBigIntegerField(db_comment='分类视频ID')
    is_local = models.PositiveIntegerField(db_comment='上传到本地服务器10是，20是外部视频')
    url = models.CharField(max_length=200, db_comment='外部视频URL')
    name = models.CharField(max_length=100, db_comment='视频名称')
    introduce = models.TextField(blank=True, null=True, db_comment='视频介绍')
    is_show = models.PositiveIntegerField(db_comment='是否显示10显示20不显示')
    admin_id = models.PositiveIntegerField(db_comment='创建者ID')
    count = models.PositiveIntegerField(db_comment='浏览数')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    pic = models.CharField(max_length=200, blank=True, null=True, db_comment='封面图片url')
    file = models.CharField(max_length=200, blank=True, null=True, db_comment='视频文件url')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'video'
        db_table_comment = '视频表'
