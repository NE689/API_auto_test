from common.yaml_util import YamlUtil

def test_yaml():

    data=YamlUtil().read_yaml("F:/API_auto_test/config/config.yaml")

    print(data)