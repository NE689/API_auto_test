import yaml


class YamlUtil:

    # 静态方法 : 不需要创建对象就能调用
    # 读取yaml不依赖对象状态,所以不需要实例化
    @staticmethod
    def read_yaml(yaml_path):
        with open(yaml_path, mode="r", encoding="utf-8") as f:

            # yaml.safe_load把: yaml 转成 Python 字典
            value = yaml.safe_load(f)
            return value

    @staticmethod
    def write_yaml(yaml_path,data):
        with open(yaml_path, mode="a", encoding="utf-8") as f:
            yaml.dump(data=data,stream=f,allow_unicode=True)

    @staticmethod
    def clear_yaml(yaml_path):
        with open(yaml_path, mode="w", encoding="utf-8") as f:
            f.truncate()

    @staticmethod
    def extract_testcase(yaml_path,case_name):

        data=YamlUtil().read_yaml(yaml_path)

        return data[case_name]