from django.db import models
from models.BaseMode import BaseModel

class ProductCate(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='产品分类ID')
    parent_id = models.PositiveBigIntegerField(db_comment='父产品分类ID')
    name = models.CharField(max_length=100, db_comment='产品分类名称')
    is_show = models.PositiveIntegerField(db_comment='是否显示10是显示，20不是')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    url = models.CharField(max_length=200, db_comment='产品分类外部url')
    description = models.CharField(max_length=100, blank=True, null=True, db_comment='分类描述')
    pic = models.CharField(max_length=100, blank=True, null=True, db_comment='产品分类图片url')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'product_cate'
