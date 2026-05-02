from django.db import models
from models.BaseMode import BaseModel

class AdminGroup(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='ID')
    parent_id = models.PositiveBigIntegerField(db_comment='父ID 0是顶级')
    name = models.CharField(max_length=50, blank=True, null=True, db_comment='分组名称')
    permission_ids = models.TextField(blank=True, null=True, db_comment='permission_id集合')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')

    class Meta:
        managed = False
        db_table = 'admin_group'
        db_table_comment = 'admin权限组'
