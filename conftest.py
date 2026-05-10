'''
pytest 特殊文件
pytest 会：
自动加载
不需要 import。
'''

import pytest

from common.requests_util import RequestsUtil


@pytest.fixture(scope="session")
def login_fixture():

    print("开始登录")

    response = RequestsUtil().send_request(
        method="post",
        url="/post",
        json={
            "username": "admin",
            "password": "123456"
        }
    )

    token = response.json()["json"]["username"]

    yield token

    print("测试结束")