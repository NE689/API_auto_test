from common.log_util import LogUtil

def test_log():

    logger=LogUtil.create_log()

    logger.info("这是info日志")

    logger.info("这是error日志")