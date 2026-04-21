from django.db import models
from models.BaseMode import BaseModel


class News(BaseModel):
    id = models.BigAutoField(primary_key=True)
    news_cate_id = models.PositiveBigIntegerField(db_comment='新闻分类ID')
    title = models.CharField(max_length=100, db_comment='新闻标题')
    short_title = models.CharField(max_length=100, blank=True, null=True, db_comment='新闻短标题')
    content = models.TextField(blank=True, null=True, db_comment='新闻内容')
    admin_id = models.PositiveIntegerField(db_comment='创建者ID')
    count = models.PositiveIntegerField(blank=True, null=True, db_comment='浏览数')
    is_show = models.PositiveIntegerField(db_comment='10是默认显示，20是不显示')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    start_time = models.DateTimeField(blank=True, null=True, db_comment='开始时间')
    end_time = models.DateTimeField(blank=True, null=True, db_comment='结束时间')
    pic = models.CharField(max_length=100, blank=True, null=True, db_comment='图片大图')
    pics = models.CharField(max_length=500, blank=True, null=True, db_comment='新闻图集')
    seo_title = models.CharField(max_length=200, blank=True, null=True, db_comment='seo标题')
    seo_keyword = models.TextField(blank=True, null=True, db_comment='seo关键词')
    seo_description = models.TextField(blank=True, null=True, db_comment='seo描述')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'news'
        db_table_comment = '新闻表'
