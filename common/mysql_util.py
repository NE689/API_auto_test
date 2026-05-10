import pymysql
from pymysql import charset

from common.yaml_util import YamlUtil

class MysqlUtil:

    def __init__(self):

        mysql_conf=YamlUtil().read_yaml("config/config.yaml")["mysql"]

        # 建立数据库连接
        self.connect=pymysql.connect(
            host=mysql_conf["host"],
            port=mysql_conf["port"],
            user=mysql_conf["user"],
            password=mysql_conf["password"],
            database=mysql_conf["database"],
            charset=mysql_conf["charset"]
        )

        # cursor : SQL执行器
        self.cursor=self.connect.cursor()

    # 执行SQL
    def excute_sql(self,sql):

        self.cursor.execute(sql)

        # fetchall():获取所有查询结果
        result =self.cursor.fetchall()

        return result

    def close(self):

        self.cursor.close()

        self.connect.close()