from common.requests_util import RequestsUtil


def test_extract_token():

    response = RequestsUtil().send_request(
        method="post",
        url="/post",
        json={
            "token": "abcdefg123456"
        }
    )

    fake_response={
        "token": "abcdefg123456"
    }

    # 模拟接口返回token ：提取token
    class FakeResponse:

        @staticmethod
        def json():
            return fake_response

    RequestsUtil().extract_data(
        FakeResponse(),
        "token"
    )