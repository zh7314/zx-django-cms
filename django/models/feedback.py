from django.db import models
from models.BaseMode import BaseModel


class Feedback(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='ID')
    nick_name = models.CharField(max_length=30, blank=True, null=True, db_comment='反馈昵称')
    contact = models.CharField(max_length=50, blank=True, null=True, db_comment='联系方式')
    content = models.TextField(blank=True, null=True, db_comment='反馈内容')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'feedback'
        db_table_comment = '反馈表'
