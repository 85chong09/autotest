# Pytest 自动化测试框架

## 项目介绍

本项目是一个基于 pytest 的自动化测试框架，采用分层设计 + 数据驱动 + fixture 统一管理，支持多环境、多类型用例，具备良好的扩展性和维护性。

## 功能特性

- **分层设计**：采用模块化的分层结构，便于代码管理和维护
- **数据驱动**：支持从配置文件和数据文件中读取测试数据
- **Fixture 统一管理**：使用 pytest 的 fixture 机制管理测试资源
- **多环境支持**：通过配置文件支持不同环境的测试
- **多类型用例**：支持 API、UI、APP、性能和安全测试
- **多并发执行**：使用 xdist 插件支持并发执行测试
- **用例标记**：支持优先级、跳过、失败重试等标记
- **装饰器管理**：使用装饰器管理日志和其他横切关注点
- **Allure 报告**：集成 Allure 报告，支持请求/响应、日志定位、失败截图等功能

## 项目结构

```
autotest/
├── api/                # API 测试模块
│   ├── api_base.py     # API 测试基础类
│   └── test_api.py     # API 测试用例
├── ui/                 # UI 测试模块
│   ├── ui_base.py      # UI 测试基础类
│   ├── conftest.py     # UI 测试 fixture 配置
│   └── test_ui.py      # UI 测试用例
├── app/                # APP 测试模块
│   ├── app_base.py     # APP 测试基础类
│   ├── conftest.py     # APP 测试 fixture 配置
│   └── test_app.py     # APP 测试用例
├── performance/        # 性能测试模块
│   ├── locustfile.py   # Locust 性能测试配置
│   └── test_performance.py  # 性能测试用例
├── security/           # 安全测试模块
│   ├── bandit.yaml     # Bandit 配置文件
│   └── test_security.py  # 安全测试用例
├── common/             # 公共模块
│   ├── config.py       # 配置管理
│   ├── logger.py       # 日志管理
│   └── decorators.py   # 装饰器
├── config/             # 配置文件目录
│   └── config.yaml     # 主配置文件
├── data/               # 测试数据目录
├── reports/            # 测试报告目录
├── pytest.ini          # pytest 配置文件
├── requirements.txt    # 依赖包文件
└── README.md           # 项目说明文件
```

## 环境要求

- Python 3.7+
- pip

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行测试

### 运行所有测试

```bash
pytest
```

### 运行指定模块的测试

```bash
# 运行 API 测试
pytest api/test_api.py -v

# 运行 UI 测试
pytest ui/test_ui.py -v

# 运行 APP 测试
pytest app/test_app.py -v

# 运行性能测试
pytest performance/test_performance.py -v

# 运行安全测试
pytest security/test_security.py -v
```

### 运行指定标记的测试

```bash
# 运行 smoke 测试
pytest -m smoke

# 运行 high 优先级测试
pytest -m high

# 运行 API 测试中的 smoke 测试
pytest api/test_api.py -m smoke
```

### 并发执行测试

```bash
# 使用 4 个进程并发执行测试
pytest -n 4
```

## 查看报告

### 生成 Allure 报告

```bash
pytest --alluredir=./reports/allure-results
```

### 查看 Allure 报告

```bash
allure serve ./reports/allure-results
```

## 配置说明

### 环境配置

在 `config/config.yaml` 文件中配置不同环境的测试配置：

```yaml
environments:
  dev:
    base_url: "https://jsonplaceholder.typicode.com"
    ui_url: "https://example.com"
    app_url: "com.example.app"
  test:
    base_url: "https://jsonplaceholder.typicode.com"
    ui_url: "https://example.com"
    app_url: "com.example.app"
  prod:
    base_url: "https://jsonplaceholder.typicode.com"
    ui_url: "https://example.com"
    app_url: "com.example.app"
```

### 运行环境切换

通过设置环境变量 `ENV` 来切换运行环境：

```bash
# 在 dev 环境运行测试
set ENV=dev && pytest

# 在 test 环境运行测试
set ENV=test && pytest

# 在 prod 环境运行测试
set ENV=prod && pytest
```

## 测试用例编写规范

1. **文件命名**：测试文件以 `test_` 开头，测试类以 `Test` 开头，测试方法以 `test_` 开头
2. **标记使用**：使用 pytest 的标记功能标记测试用例的类型、优先级等
3. **Fixture 使用**：使用 fixture 管理测试资源，如 API 客户端、UI 驱动等
4. **Allure 集成**：使用 Allure 的注解标记测试用例的功能、故事等
5. **日志记录**：使用公共的日志模块记录测试过程中的日志

## 扩展指南

### 添加新的测试模块

1. 在项目根目录创建新的测试模块目录，如 `database/`
2. 在新目录中创建基础类和测试用例文件
3. 在 `pytest.ini` 文件中添加新的标记

### 添加新的测试用例

1. 在相应的测试模块目录中创建测试用例文件
2. 编写测试类和测试方法
3. 使用适当的标记和 Allure 注解

### 自定义 fixture

在 `conftest.py` 文件中添加自定义的 fixture，用于管理测试资源。

## 常见问题

### 依赖安装失败

如果遇到依赖安装失败的问题，可以尝试：

1. 升级 pip 到最新版本
2. 使用虚拟环境
3. 检查网络连接

### 测试执行失败

如果测试执行失败，可以：

1. 查看测试日志
2. 检查测试环境配置
3. 检查测试数据

### Allure 报告生成失败

如果 Allure 报告生成失败，可以：

1. 确保安装了 allure-commandline
2. 检查测试执行过程中是否有错误
3. 确保测试结果目录存在

## 总结

本框架提供了一个完整的自动化测试解决方案，支持多种类型的测试，具备良好的扩展性和维护性。通过合理的分层设计和模块化结构，可以快速添加新的测试用例和测试类型，提高测试效率和质量。
