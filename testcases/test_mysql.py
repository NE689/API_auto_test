from common.mysql_util import MysqlUtil


def test_mysql():
    mysql = MysqlUtil()

    sql = '''
    select * from user
    where username='admin';
    '''

    result = mysql.excute_sql(sql)

    print(result)

    # 查询结果不能为空
    assert result != ()

    mysql.close()
