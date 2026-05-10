class AssertUtil:

    @staticmethod
    def assert_code(actual_code, expected_code):

        assert actual_code == expected_code, \
            f"状态码断言失败，实际结果:{actual_code}，预期结果:{expected_code}"

    @staticmethod
    def assert_body(body, expected_body):

        assert expected_body in body, \
            f"响应内容断言失败，实际结果:{body}，预期包含:{expected_body}"

    @staticmethod
    def assert_mysql(result):

        assert result != (), \
            "数据库断言失败，查询结果为空"

    @staticmethod
    def assert_key(key, dict_data):

        assert key in dict_data, \
            f"key断言失败，{key} 不存在"