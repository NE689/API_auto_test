# 接口自动化测试框架

## 项目介绍

基于 Python + pytest 搭建的企业级接口自动化测试框架。

项目实现了：

- requests 二次封装
- yaml 数据驱动
- logging 日志管理
- token 接口关联
- allure 测试报告
- MySQL 数据库校验
- pytest fixture 前后置处理

用于学习企业接口自动化测试框架设计思想。


---

## 技术栈

- Python
- pytest
- requests
- PyYAML
- logging
- allure
- pymysql

---

## 项目结构

```text
api_auto_test/

├── common/
│   ├── requests_util.py    # requests封装
│   ├── yaml_util.py        # yaml工具类
│   ├── log_util.py         # 日志工具类
│   ├── mysql_util.py       # mysql工具类
│   └── assert_util.py      # 公共断言工具类
│
├── config/
│   └── config.yaml
│
├── data/
│   └── login.yaml
│
├── extract/
│   └── extract.yaml
│
├── logs/
│
├── report/
│
├── testcases/
│   ├── test_login.py
│   ├── test_mysql.py
│   └── test_register.py
│
├── conftest.py             # fixture配置
├── pytest.ini
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 功能模块

### 1. requests 二次封装

统一接口请求入口。

### 2. yaml 数据驱动

实现测试数据与代码分离。

### 3. token 接口关联

自动提取 token 并自动加入 headers。

### 4. logging 日志管理

实现控制台日志和文件日志。

### 5. allure 测试报告

生成可视化测试报告。

### 6. MySQL 数据库校验

实现接口 + 数据库双重断言。

### 7. fixture 前后置处理

使用 pytest fixture 实现测试前后置逻辑。

### 8. 公共断言封装

统一封装状态码断言、
响应断言、
数据库断言等。

---

## 安装依赖

```bash
pip install -r requirements.txt
```

---

## 执行测试

```bash
pytest
```

---

## 生成 allure 报告

```bash
pytest --alluredir=./report/temp

allure generate ./report/temp -o ./report/html --clean

allure open ./report/html
```

---

## 项目亮点

1. 使用 requests.session 实现会话保持
2. 封装 RequestsUtil 实现统一请求入口
3. 使用 yaml 实现数据驱动
4. 使用 fixture 实现前后置处理
5. 实现 token 自动关联
6. 集成 allure 实现可视化测试报告
7. 支持 MySQL 数据库校验
8. 封装公共断言工具提升可维护性
9. 使用 logging 实现日志分级管理