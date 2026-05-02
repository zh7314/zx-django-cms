from django.db import models
from models.BaseMode import BaseModel


class Message(BaseModel):
    id = models.BigAutoField(primary_key=True)
    type = models.PositiveIntegerField(blank=True, null=True, db_comment='10免费找货，20集中采购，30委托寄售')
    mobile = models.CharField(max_length=60, blank=True, null=True, db_comment='手机')
    real_name = models.CharField(max_length=60, blank=True, null=True, db_comment='联系人名称')
    email = models.CharField(max_length=64, blank=True, null=True, db_comment='电子邮箱')
    ip = models.CharField(max_length=60, blank=True, null=True, db_comment='ip')
    status = models.IntegerField(blank=True, null=True, db_comment='10未处理20已处理')
    title = models.CharField(max_length=80, blank=True, null=True, db_comment='标题')
    content = models.TextField(blank=True, null=True, db_comment='内容')
    pics = models.TextField(blank=True, null=True, db_comment='上传图片路径')
    is_sent = models.IntegerField(db_comment='10默认100成功')
    remark = models.CharField(max_length=200, blank=True, null=True, db_comment='处理备注')
    platform = models.CharField(max_length=10, blank=True, null=True, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'message'
        db_table_comment = '客户留言板表'
