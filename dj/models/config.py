from django.db import models
from models.BaseMode import BaseModel


class Config(BaseModel):
    id = models.BigAutoField(primary_key=True)
    type = models.CharField(max_length=50, blank=True, null=True, db_comment='标签/类型')
    name = models.CharField(max_length=50, blank=True, null=True, db_comment='名称')
    value = models.CharField(max_length=500, blank=True, null=True, db_comment='值')

    class Meta:
        managed = False
        db_table = 'config'
        db_table_comment = '配置表'
