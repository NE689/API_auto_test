from unittest import result

from common.mysql_util import MysqlUtil


def test_register():
    username = "admin"

    mysql = MysqlUtil()

    sql = f"""
        select * from user
        where username='{username}';
        """
    result = mysql.excute_sql(sql)

    print(result)

    assert result != ()

    mysql.close()
