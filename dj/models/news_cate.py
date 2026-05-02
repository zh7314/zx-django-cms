from django.db import models
from models.BaseMode import BaseModel

class NewsCate(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='ID')
    parent_id = models.PositiveBigIntegerField(db_comment='父分类ID')
    name = models.CharField(max_length=50, db_comment='新闻分类名称')
    is_show = models.PositiveIntegerField(db_comment='10是默认显示，20是不显示')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'news_cate'
        db_table_comment = 'CMS新闻分类表'
