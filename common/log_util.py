import logging


class LogUtil:

    @staticmethod
    def create_log():

        # 创建日志器
        logger=logging.getLogger()

        # 设置日志级别
        logger.setLevel(logging.INFO)   # 只记录 INFO 以上日志

        # 创建控制台handler
        stream_handler=logging.StreamHandler()    # 输出到控制台 ，以后终端会显示日志。

        # 文件handler
        file_handler=logging.FileHandler(
            filename="logs/test.log",
            encoding="utf-8"
        )

        # 设置日志格式
        formatter=logging.Formatter(
            # 时间  日志等级  日志内容
            "%(asctime)s %(levelname)s %(message)s"
        )

        # handler绑定格式
        stream_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # logger绑定handler
        logger.addHandler(stream_handler)
        logger.addHandler(file_handler)

        return logger