class Global:
    # 接口返回成功
    SUCCESS = 200
    # 接口返回错误
    FAIL = 400
    # 需要授权
    GRANT = 401

    CODE = 'code'

    DATA = 'data'

    MESSAGE = 'msg'

    UPLOAD_URL = 'upload'

    IS_DELETE = 'is_delete'

    # 后台token名称
    API_TOKEN = 'X-Token'
    """
    因为django的http header的特殊参数转换
    头 Token → HTTP_TOKEN
    头 token → HTTP_TOKEN
    头 User-Token → HTTP_USER_TOKEN
    头 Authorization → HTTP_AUTHORIZATION
    """
    DJ_TOKEN_NAME = 'HTTP_X_TOKEN'

    TOKEN_TIME = 24 * 3600
    # TOKEN_TIME = 100
