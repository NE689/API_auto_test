from common.assert_util import AssertUtil


def test_login(login_fixture):

    print(login_fixture)

    AssertUtil.assert_body(
        login_fixture,
        "admin"
    )