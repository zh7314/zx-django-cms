from django.db import models
from django.utils import timezone


class BaseModel(models.Model):
    """ 基础模型 自动维护创建/更新时间 """
    # 创建时间：只在新增时自动写入
    create_at = models.DateTimeField(default=timezone.now, db_comment='创建时间')

    # 更新时间：每次保存都会自动更新
    update_at = models.DateTimeField(auto_now=True, db_comment='更新时间')

    class Meta:
        # 抽象模型，不会生成表
        abstract = True
