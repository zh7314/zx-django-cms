from django.db import models

from models.BaseMode import BaseModel

class FriendLink(BaseModel):
    id = models.BigAutoField(primary_key=True, db_comment='ID')
    title = models.CharField(max_length=100, db_comment='标题')
    url = models.CharField(max_length=200, db_comment='URL')
    is_follow = models.PositiveIntegerField(db_comment='是否follow 10是，20不是')
    is_show = models.PositiveIntegerField(db_comment='10是显示，20是不显示')
    sort = models.PositiveIntegerField(db_comment='排序越小越往前')
    pic = models.CharField(max_length=200, blank=True, null=True, db_comment='图片地址')
    platform = models.CharField(max_length=10, db_comment='平台类型')
    lang = models.CharField(max_length=10, db_comment='语言类型')

    class Meta:
        managed = False
        db_table = 'friend_link'
