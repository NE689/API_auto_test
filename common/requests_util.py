import requests
from common.yaml_util import YamlUtil


class RequestsUtil:
    # 会话对象 : 自动保存请求状态，接口关联测试必须用 session
    # 类属性 : 所有请求共用一个 session，登录状态共享
    session = requests.session()

    def send_request(self, method, url, **kwargs):

        base_url = YamlUtil().read_yaml("F:/API_auto_test/config/config.yaml")["base"]["base_url"]

        url = base_url + url

        # 读取token
        try:
            token=YamlUtil().read_yaml("extract/extract.yaml")["token"]

            headers=kwargs.get("headers",{})

            # 自动把token加入请求头 -->自动化关联
            headers["token"]=token

            kwargs["headers"]=headers
        except:
            pass

        # requests.request() --> 统一请求入口，企业更常用
        # 而不是requests.get()/requests.post()
        response = requests.request(
            method=method,
            url=url,
            **kwargs  # 接收不确定数量参数
        )

        return response

    # 从响应中提取数据
    @staticmethod
    def extract_data(response, extract_info):

        value = response.json()[extract_info]

        data = {
            extract_info: value
        }

        YamlUtil().clear_yaml("F:/API_auto_test/extract/extract.yaml")

        YamlUtil().write_yaml(
            "F:/API_auto_test/extract/extract.yaml",
            data
        )
