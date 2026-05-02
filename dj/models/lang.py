from django.db import models
from models.BaseMode import BaseModel


class Lang(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='自增ID')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    name = models.CharField(max_length=20, blank=True, null=True, db_comment='语言名称')
    value = models.CharField(max_length=20, blank=True, null=True, db_comment='语言值')

    class Meta:
        managed = False
        db_table = 'lang'
        db_table_comment = 'lang语言表'
