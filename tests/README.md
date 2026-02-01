# 测试说明

本目录包含当前教学示例工程（`backend/`）的 pytest 单元测试。

## 测试结构

```
tests/
├── conftest.py                         # pytest配置和公共fixtures
├── backend/
│   ├── apis/
│   │   ├── test_demo_api.py            # 基础示例：demo_api 关键路径
│   │   └── test_flatness_executor.py   # 组合示例：平坦度执行器关键路径
│   └── models/
│       ├── test_demo_models.py         # Demo Pydantic 模型
│       └── test_flatness_db_models.py  # Flatness DB 模型
```

## 运行测试

### 运行所有测试（推荐使用项目 .venv）
```bash
.\.venv\Scripts\python -m pytest -q
```

### 运行特定模块的测试
```bash
# 运行API测试
pytest tests/backend/apis/

# 运行模型测试
pytest tests/backend/models/

# 运行服务测试
pytest tests/backend/service/
```

### 运行特定测试文件
```bash
pytest tests/backend/apis/test_api.py
```

### 运行特定测试类
```bash
pytest tests/backend/apis/test_api.py::TestUserAPI
```

### 运行特定测试方法
```bash
pytest tests/backend/apis/test_api.py::TestUserAPI::test_create_user_success
```

## 测试覆盖的功能（低覆盖率但覆盖主路径）

- **基础示例**：`backend/apis/demo_api.py` 的 action 回显/二进制摘要
- **组合示例**：`backend/apis/flatness/test_executor.py` 的数据采集主循环关键路径（用 fake driver）
- **数据库**：`backend/models/flatness_db_models.py` 的 points_json 编解码辅助

### 服务测试
#### Config (test_config.py)
- 配置文件加载
- 日志配置
- 配置验证

#### Service (test_service.py)
- UVAppService类功能
- FastAPI应用初始化
- 数据库连接配置
- Action装饰器功能

## 测试配置

测试使用以下配置：
- 临时SQLite数据库用于测试
- Mock对象模拟外部依赖
- Fixtures提供测试数据
- 自动清理测试资源

## 注意事项

1. 测试使用临时数据库，不会影响生产数据
2. 所有测试都是独立的，可以并行运行
3. 测试覆盖了正常情况和异常情况
4. 使用了适当的Mock来隔离测试单元
