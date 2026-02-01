# ScopeFlatnessTest（UVerse uvapi + RDesign 教学示例工程）

本工程以"示波器平坦度测试"为综合示例，补齐并拆分出 uvapi 的核心能力教学页面，方便开发者在 **UVerse 平台运行时**直观体验：

- **action**：前后端传输数字、字符串、数组、字典、时间、二进制（base64）等多类型数据
- **attributes**：测试/任务状态与进度推送（实时同步到前端）
- **notice**：向平台推送带按钮回调的通知
- **logging**：向平台日志面板输出 info/error
- **pyvisa_uv**：最简 SCPI 执行器（`pyvisa.ResourceManager('@uv')`）
- **database**：综合示例（平坦度测试结果落库 + 历史查询）

## 技术栈

| 类别 | 技术 | 版本 |
|------|------|------|
| **后端框架** | uvapi (基于 FastAPI) | 0.12.0 |
| **Python** | Python | 3.13 |
| **数据库** | SQLModel (SQLite) | 0.0.24 |
| **仪器通信** | PyVISA | 1.15.0 |
| **前端框架** | Vue 3 (Composition API) | 3.5.18 |
| **类型系统** | TypeScript | 5.8.0 |
| **构建工具** | Vite | 7.0.6 |
| **UI 组件库** | @rigol/rdesign | 0.1.19 |
| **前端 SDK** | @rigol/uv-api | 0.1.5 |
| **图表库** | ECharts + vue-echarts | 5.5.1 / 7.0.3 |

## 快速开始

```bash
# 安装依赖
uvpkg install

# 启动（开发模式）
uvpkg run dev
```

访问：
- 前端：`http://localhost:5173/apps/67f1967728e748d790ddd5465326bcf3/`
- 后端（FastAPI）：`http://localhost:9898`

## 项目结构

```
code_review/
├── backend/                          # 后端代码
│   ├── apis/                         # API 模块
│   │   ├── demo_api.py               # 基础示例 API（action/attributes/notice/logging/pyvisa）
│   │   └── flatness/                 # 平坦度测试模块
│   │       ├── flatness_api.py       # 平坦度测试 API + 数据库操作
│   │       ├── instrument_driver.py  # 仪器驱动封装
│   │       └── test_executor.py      # 测试执行器
│   ├── models/                       # 数据模型
│   │   ├── attributes.py             # 属性组定义（FlatnessTestAttributes/DemoTaskAttributes）
│   │   ├── demo_models.py            # 基础示例模型
│   │   ├── flatness_models.py        # 平坦度测试模型
│   │   └── flatness_db_models.py     # 数据库模型（FlatnessRun）
│   ├── stub/self/                    # 自动生成的后端 stub
│   ├── db.py                         # 数据库初始化
│   └── main.py                       # 后端入口
├── frontend/                         # 前端代码
│   └── src/
│       ├── components/               # Vue 组件
│       │   ├── DemoHub.vue           # 主页面（左右分栏布局）
│       │   ├── demos/                # 基础示例组件
│       │   │   ├── ActionDemo.vue    # Action 多类型参数演示
│       │   │   ├── AttributesDemo.vue# Attributes 状态推送演示
│       │   │   ├── NoticeDemo.vue    # Notice 通知演示
│       │   │   ├── LoggingDemo.vue   # Logging 日志演示
│       │   │   └── PyvisaScpiDemo.vue# PyVISA SCPI 演示
│       │   └── flatness/             # 综合示例组件
│       │       ├── FlatnessTest.vue  # 平坦度测试主组件
│       │       └── FlatnessWithDbDemo.vue # 平坦度测试 + 数据库演示
│       ├── stub/self/                # 自动生成的前端客户端
│       │   ├── actions.ts            # RESTful API 客户端
│       │   └── attributes.ts         # WebSocket 属性订阅
│       ├── pages/                    # 页面组件
│       ├── locale/                   # 国际化配置
│       ├── router/                   # 路由配置
│       └── styles/                   # 样式文件
├── tests/                            # 测试代码
├── app_config.toml                   # 应用配置
├── pyproject.toml                    # Python 项目配置
└── README.md                         # 本文档
```

## UI 结构

应用首页为**左右切分布局**：
- **左侧两级菜单**：基础示例 / 综合示例
- **右侧操作区**：选择示例后显示对应操作页面

入口页面：`frontend/src/pages/HomePage.vue`

## 基础示例（uvapi）

后端集中在：`backend/apis/demo_api.py`

### Action：多类型参数

- **后端 action**：`demo_action_echo(payload: DemoActionPayload) -> DemoActionResult`
- **前端组件**：`frontend/src/components/demos/ActionDemo.vue`
- **数据模型**：`backend/models/demo_models.py`
- **特性**：支持数字、字符串、数组、字典、时间戳、二进制（Base64）等多类型参数

### Attributes：状态/进度推送

- **属性组**：`backend/models/attributes.py` 的 `DemoTaskAttributes`
- **后端 actions**：`demo_task_start` / `demo_task_stop` / `demo_task_reset`
- **前端组件**：`frontend/src/components/demos/AttributesDemo.vue`
- **前端订阅**：`useDemoTask()` 钩子（自动生成在 `stub/self/attributes.ts`）

### Notice：平台通知（带按钮回调）

- **后端 action**：`demo_notice_send` 推送通知
- **回调 action**：`demo_notice_ack`
- **前端组件**：`frontend/src/components/demos/NoticeDemo.vue`
- **关键点**：使用 `UV_NOTICE.info(title, content, callbacks)`，回调目标通过 `path="self.action_name"` 指定

### Logging：平台日志

- **后端 action**：`demo_logging_emit`
- **前端组件**：`frontend/src/components/demos/LoggingDemo.vue`
- **关键点**：`UV_LOGGER.info(msg, code)` / `UV_LOGGER.error(msg, code)`

### PyVISA_UV：最简 SCPI

- **后端 actions**：`demo_scpi_query(request)` / `demo_scpi_write(visa_address, command, timeout_ms)`
- **前端组件**：`frontend/src/components/demos/PyvisaScpiDemo.vue`
- **关键点**：`pyvisa.ResourceManager('@uv')` 会走 `pyvisa_uv` 后端并通过平台仪器管理器申请/释放会话

## 综合示例（平坦度 + database）

后端位于：`backend/apis/flatness/flatness_api.py`

### 平坦度测试

- **功能**：DUT (被测设备) + RSA (频谱分析仪) + DG (信号发生器) 陪测流程
- **属性组**：`FlatnessTestAttributes`（实时推送测试状态、进度、数据点）
- **前端组件**：`frontend/src/components/flatness/FlatnessWithDbDemo.vue`
- **主要 actions**：
  - `list_visa_resources()` - 获取可用 VISA 资源
  - `connect_instrument(request)` - 连接仪器
  - `disconnect_instrument(type)` - 断开仪器
  - `start_flatness_test(request)` - 启动测试
  - `stop_flatness_test()` - 停止测试
  - `get_test_status()` / `get_test_result()` - 查询状态/结果

### 数据库落库与历史查询

- **数据表**：`backend/models/flatness_db_models.py` 的 `FlatnessRun`
- **数据库配置**：SQLite (`sqlite:///code_review.db`)
- **主要 actions**：
  - `save_flatness_run(note) -> run_id` - 保存测试结果
  - `list_flatness_runs(limit) -> FlatnessRunRead[]` - 查询历史列表
  - `get_flatness_run(run_id) -> FlatnessRunRead` - 获取详情
- **数据库初始化**：`backend/db.py` 的 `ensure_db()` 方法（幂等）

## Stub 生成（重要）

修改后端 action / attributes 后，需要重新生成前端 TypeScript 客户端：

```bash
uvpkg stub
```

生成位置：
- 前端：`frontend/src/stub/self/actions.ts`、`frontend/src/stub/self/attributes.ts`
- 后端：`backend/stub/self/action.py`

**注意**：不要手动编辑 `stub/` 目录下的文件，它们会在下次运行 `uvpkg stub` 时被覆盖。

## 配置说明

`app_config.toml` 已启用两个 API 模块：
- `backend.apis.flatness.flatness_api`（平坦度综合示例）
- `backend.apis.demo_api`（基础示例合集）

主要配置项：
- `id`: 应用唯一标识
- `apis`: 要加载的 API 模块列表
- `database_addr`: 数据库连接字符串
- `attributes_auto_push`: 是否自动推送属性
- `attributes_push_interval`: 属性推送间隔（秒）

## 测试

```bash
# 运行所有测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=backend --cov-report=html
```

## 相关文档

- [前端开发文档](./frontend/README.md) - 前端详细开发指南

## 许可证

Copyright © 2026 RIGOL Technology
