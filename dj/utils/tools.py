import hashlib
import html
import json
import random
import time
import uuid
from pprint import pprint
from typing import Any

from django import forms
from django.http import HttpRequest
from django.views.decorators.http import require_http_methods

require_post_safe = require_http_methods(['POST', 'OPTIONS'])


def is_empty(var):
    return not var


def html_filter(param: Any) -> Any:
    """
    需要html转义和去除空格的参数
    :param param: 过滤的参数
    """
    if is_empty(param):
        return ""
    # 先转字符串 + 去两端空格
    s = str(param).strip()
    # 转义 HTML（双引号、单引号、尖括号全部转义，和 ENT_QUOTES 一致）
    return html.escape(s, quote=True)


def parameter_check(param: Any, expect_data_type: str, default_value: Any) -> Any:
    """
       如果是 double 的话，也使用 float，需要处理其他类型数据自己添加。

       Args:
           param: 需要处理的参数
           expect_data_type: 期望返回数据类型
           default_value: 如果没有值返回的默认值

       Returns:
           处理后的结果

       Raises:
           Exception: 当参数无效时抛出异常
       """
    if is_empty(param):
        return default_value

    # 类型转换（Python 3.10+ match 语法）
    match expect_data_type:
        case "int":
            return int(html_filter(param))
        case "float":
            return float(html_filter(param))
        case "string":
            return html_filter(param)
        case "array":
            return list(param)
        case "bool":
            return bool(html_filter(param))
        case _:
            raise Exception("数据类型不存在")


def input_param(request: HttpRequest, key: str = None, default: Any = None) -> Any:
    """
    模仿 Laravel $request->input()
    支持：GET、POST、JSON、点语法 data.user.name
    """
    # 1. 优先从 POST 获取
    if key in request.POST:
        return request.POST[key]

    # 2. 其次从 GET 获取
    if key in request.GET:
        return request.GET[key]

    # 3. 尝试解析 JSON
    try:
        data = json.loads(request.body)
        if isinstance(data, dict):
            # 支持点语法：user.name → ["user"]["name"]
            if "." in key:
                keys = key.split(".")
                val = data
                for k in keys:
                    if isinstance(val, dict) and k in val:
                        val = val[k]
                    else:
                        return default
                return val
            # 普通 key
            if key in data:
                return data[key]
    except:
        pass

    # 都没找到 → 返回默认值
    return default


def get_input_json(request: HttpRequest, default: Any = None) -> Any:
    # 3. 尝试解析 JSON
    try:
        data = json.loads(request.body)
        if isinstance(data, dict):
            return data
    except:
        pass

    # 都没找到 → 返回默认值
    return default


def format_form_errors(form: forms):
    errors = {}
    for field, msgs in form.errors.items():
        errors[field] = msgs[0]
    return errors


def md5(s: str = '') -> str:
    return hashlib.md5(s.encode()).hexdigest()


def get_token(sid: str | int | float = None) -> str:
    # 生成随机数：mt_rand(1000,9999) + mt_rand(100,999)
    part1 = str(random.randint(1000, 9999))
    part2 = str(random.randint(100, 999))

    # uniqid() 对应 Python uuid1() 前13位
    uniq_id = uuid.uuid1().hex[:13]

    # microtime(true) 对应 time.time()
    micro_time = str(time.time())

    # 拼接字符串
    if not sid:
        token_str = part1 + part2 + uniq_id + micro_time
    else:
        token_str = part1 + part2 + uniq_id + micro_time + str(sid)

    # md5 后返回
    return md5(token_str)


def uniqid(length: int = 13) -> str:
    return str(uuid.uuid1().hex[:length])


def p(data: Any):
    pprint(data)


def pp(data: Any):
    pprint(data)
    exit()
