from django.db import models
from models.BaseMode import BaseModel


class Platform(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='自增ID')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    name = models.CharField(max_length=20, blank=True, null=True, db_comment='名称')
    value = models.CharField(max_length=20, blank=True, null=True, db_comment='值')

    class Meta:
        managed = False
        db_table = 'platform'
        db_table_comment = 'platform平台表'
