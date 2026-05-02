from django.db import models
from models.BaseMode import BaseModel

class File(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='文件ID')
    file_name = models.CharField(max_length=50, blank=True, null=True, db_comment='文件名称')
    file_path = models.CharField(max_length=100, db_comment='文件路径')
    file_size = models.PositiveIntegerField(blank=True, null=True, db_comment='文件大小')

    class Meta:
        managed = False
        db_table = 'file'
