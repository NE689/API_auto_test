import os

# 一键执行

os.system(
    "pytest --alluredir=./report/temp"
)

os.system(
    "allure generate ./report/temp -o ./report/html --clean"
)


'''
python run.py
即可：
执行测试
生成报告
'''