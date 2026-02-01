# UV Tools Core SDK (Demo: ScopeFlatnessTest) - Frontend

基于 Vue 3 + TypeScript + Vite 构建的 RIGOL 仪器应用前端，集成了 RIGOL Design 组件库和 UV-API SDK，实现了完整的前后端分离架构。

## 项目简介

这是 UVerse Core SDK 创建的 RIGOL 仪器应用前端部分，展示了 UVerse 平台应用开发的核心能力：

- 调用后端 RESTful API（通过自动生成的客户端）
- 通过 WebSocket 实时订阅属性变更（通过自动生成的客户端）
- 使用 RIGOL Design 组件库构建界面
- 使用 ECharts 进行数据可视化
- 中英文国际化（由平台统一管控）
- 深色/浅色主题切换（由平台统一管控）
- 使用 Vue Router 进行路由管理

## 技术栈

### 核心框架

| 技术 | 版本 | 说明 |
|------|------|------|
| Vue | 3.5.18 | 渐进式 JavaScript 框架（Composition API） |
| TypeScript | 5.8.0 | 类型安全的 JavaScript 超集 |
| Vite | 7.0.6 | 新一代前端构建工具 |

### UI 组件和 SDK

| 技术 | 版本 | 说明 |
|------|------|------|
| @rigol/rdesign | 0.1.19 | RIGOL Design 组件库（基于 TDesign） |
| @rigol/uv-api | 0.1.5 | RIGOL UV-API SDK（RESTful + WebSocket） |

### 路由和国际化

| 技术 | 版本 | 说明 |
|------|------|------|
| Vue Router | 4.6.3 | Vue.js 官方路由管理器 |
| Vue I18n | 11.1.12 | Vue.js 国际化插件 |

### 开发工具

| 技术 | 版本 | 说明 |
|------|------|------|
| ESLint | 9.31.0 | JavaScript/TypeScript 代码检查工具 |
| Prettier | 3.6.2 | 代码格式化工具 |
| Less | 4.4.1 | CSS 预处理器 |
| vite-plugin-vue-devtools | 8.0.0 | Vue 开发者工具 |

### 其他

| 技术 | 版本 | 说明 |
|------|------|------|
| ECharts | 5.5.1 | 数据可视化图表库 |
| vue-echarts | 7.0.3 | ECharts Vue 3 组件封装 |
| lodash-es | 4.17.21 | 实用工具库（ES 模块版本） |

### 环境要求

- **Node.js**: ^22.16.0 或更高版本
- **npm**: 与 Node.js 一起安装

## 项目结构

```
frontend/
├── src/
│   ├── components/                   # Vue 组件
│   │   ├── DemoHub.vue               # 主页面组件（左右分栏布局）
│   │   ├── demos/                    # 基础示例组件
│   │   │   ├── ActionDemo.vue        # Action 多类型参数演示
│   │   │   ├── AttributesDemo.vue    # Attributes 状态推送演示
│   │   │   ├── NoticeDemo.vue        # Notice 通知演示
│   │   │   ├── LoggingDemo.vue       # Logging 日志演示
│   │   │   └── PyvisaScpiDemo.vue    # PyVISA SCPI 演示
│   │   └── flatness/                 # 综合示例组件
│   │       ├── FlatnessTest.vue      # 平坦度测试主组件
│   │       └── FlatnessWithDbDemo.vue# 平坦度测试 + 数据库演示
│   ├── pages/                        # 页面组件
│   │   └── HomePage.vue              # 首页（路由入口）
│   ├── router/                       # Vue Router 路由配置
│   │   └── index.ts                  # 路由定义
│   ├── locale/                       # 国际化配置
│   │   ├── index.ts                  # i18n 入口文件
│   │   ├── zh-CN.ts                  # 简体中文翻译
│   │   └── en-US.ts                  # 英文翻译
│   ├── stub/                         # 自动生成的 API 客户端
│   │   └── self/                     # 当前应用的客户端代码
│   │       ├── actions.ts            # RESTful API 客户端
│   │       └── attributes.ts         # WebSocket 属性客户端
│   ├── assets/                       # 静态资源
│   ├── styles/                       # 全局样式
│   │   ├── index.less                # 主样式入口
│   │   ├── reset.less                # CSS 重置
│   │   ├── theme-light.less          # 浅色主题变量
│   │   └── theme-dark.less           # 深色主题变量
│   ├── App.vue                       # 根组件
│   └── main.ts                       # 应用入口文件
├── public/                           # 公共静态资源
├── eslint.config.ts                  # ESLint 配置
├── .prettierrc.json                  # Prettier 配置
├── vite.config.ts                    # Vite 构建配置
├── tsconfig.json                     # TypeScript 主配置
├── package.json                      # npm 依赖和脚本配置
└── README.md                         # 本文档
```

## 快速开始

### 前置要求

- 已安装 Node.js 22.16.0 或更高版本
- 已安装 npm（随 Node.js 一起安装）
- 后端服务正在运行（参见项目根目录 README.md）

### 1. 环境变量配置

在前端项目根目录（`frontend/`）或项目根目录创建 `.env` 文件：

```env
# 应用 ID（需要与 app_config.toml 中的 id 一致）
VITE_APP_ID=67f1967728e748d790ddd5465326bcf3
```

### 2. 安装依赖

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install
```

> **提示**: 如果使用 uvpkg 工具，可以在项目根目录运行 `uvpkg install` 自动安装前后端依赖，或者 `uvpkg install frontend` 仅安装前端依赖。

### 3. 启动开发服务器

```bash
npm run dev
```

应用将在 `http://localhost:5173/apps/67f1967728e748d790ddd5465326bcf3/` 启动。

> **提示**: 如果使用 uvpkg 工具，可以在项目根目录使用 `uvpkg run dev` 同时启动前后端，或 `uvpkg run frontend` 仅启动前端。

### 4. 构建生产版本

```bash
npm run build
```

构建过程包括：
1. TypeScript 类型检查（`vue-tsc --build`）
2. Vite 生产构建（`vite build`）
3. 输出到 `frontend/dist/` 目录

> **提示**: 如果使用 uvpkg 工具，可以在项目根目录使用 `uvpkg build frontend` 构建前端。

**注意**: 项目配置了 base 路径为 `/apps/67f1967728e748d790ddd5465326bcf3`，这是 UVerse 平台的标准路径格式。

### 5. 预览生产构建

```bash
npm run preview
```

预览服务器将在 `http://localhost:4173/apps/67f1967728e748d790ddd5465326bcf3/` 启动。

## 开发指南

### 调用后端 RESTful API

前端通过自动生成的 API 客户端调用后端接口。这些客户端代码位于 `src/stub/self/actions.ts`，由 `uvpkg stub` 命令自动生成。

**示例：调用基础示例 API**

```typescript
import { Client } from '@/stub/self/actions'

const client = new Client()

// Action 示例：多类型参数回显
const testAction = async () => {
  try {
    const res = await client.demo_action_echo({
      number: 42,
      text: 'Hello',
      numbers: [1, 2, 3],
      mapping: { key: 'value' },
      when: new Date().toISOString()
    })
    console.log('Echo result:', res.result)
  } catch (error) {
    console.error('Action failed:', error)
  }
}

// 启动模拟任务
const startTask = async () => {
  await client.demo_task_start(10, 0.5)  // 10 步，每步 0.5 秒
}

// SCPI 查询
const scpiQuery = async () => {
  const res = await client.demo_scpi_query({
    visa_address: 'TCPIP::192.168.1.100::INSTR',
    command: '*IDN?',
    timeout_ms: 5000
  })
  if (res.result.ok) {
    console.log('IDN:', res.result.result)
  }
}
```

**API 客户端特性：**
- ✅ 自动生成：基于后端 `@UV_APP.action()` 装饰器自动生成
- ✅ 类型安全：完整的 TypeScript 类型定义
- ✅ 统一错误处理：SDK 自动处理网络错误和业务错误
- ✅ 自动路由：POST 请求发送到 `/workers/{action_name}`，通过请求头 `X-UV-Worker-ID` 标识应用，参数通过请求体以 MessagePack 格式传递

### WebSocket 实时属性订阅

前端可以通过 WebSocket 订阅后端属性的实时变更。属性客户端位于 `src/stub/self/attributes.ts`，同样由 `uvpkg stub` 自动生成。

**示例：订阅任务状态**

```vue
<script setup lang="ts">
import { useDemoTask } from '@/stub/self/attributes'

const store = useDemoTask()
const { state } = store
</script>

<template>
  <!-- state 是响应式数据，在模板中直接使用即可自动更新 -->
  <div>
    <p>状态: {{ state.status }}</p>
    <p>进度: {{ state.progress_percent }}%</p>
    <p>当前步骤: {{ state.current_step }} / {{ state.total_steps }}</p>
    <p>消息: {{ state.message }}</p>
    <ul>
      <li v-for="(step, index) in state.steps" :key="index">{{ step }}</li>
    </ul>
  </div>
</template>
```

**示例：订阅平坦度测试状态**

```vue
<script setup lang="ts">
import { useFlatnessTest } from '@/stub/self/attributes'

const store = useFlatnessTest()
const { state } = store
</script>

<template>
  <div>
    <!-- 仪器连接状态 -->
    <p>DUT: {{ state.dut_connected ? '已连接' : '未连接' }}</p>
    <p>RSA: {{ state.rsa_connected ? '已连接' : '未连接' }}</p>
    <p>DG: {{ state.dg_connected ? '已连接' : '未连接' }}</p>

    <!-- 测试状态 -->
    <p>测试状态: {{ state.test_status }}</p>
    <p>进度: {{ state.progress_percent }}%</p>
    <p>当前频率: {{ state.current_frequency }} Hz</p>

    <!-- 测试数据（实时更新） -->
    <p>频率点数: {{ state.frequencies.length }}</p>
  </div>
</template>
```

**WebSocket 特性：**
- ✅ 自动连接：SDK 自动建立 WebSocket 连接
- ✅ 自动重连：断线时自动重连
- ✅ 增量更新：仅推送变更的属性
- ✅ 定时快照：定期推送完整属性快照（默认 30 秒）
- ✅ Vue 响应式：与 Vue 3 响应式系统无缝集成

**消息类型：**

1. **属性变更消息** (attribute_change)
   - 当单个属性变更时推送
   - 包含属性名、旧值、新值和时间戳

2. **属性快照消息** (attribute_snapshot)
   - 定时推送完整属性状态
   - 确保客户端状态与服务端同步

### 使用 RIGOL Design 组件库

RIGOL Design 是基于 TDesign 的 RIGOL 定制组件库，提供了丰富的 UI 组件。

**基础组件示例**

```vue
<template>
  <div class="demo">
    <!-- 按钮 -->
    <r-button theme="primary" @click="handleClick">主要按钮</r-button>
    <r-button theme="success">成功按钮</r-button>
    <r-button theme="warning">警告按钮</r-button>
    <r-button theme="danger">危险按钮</r-button>
    
    <!-- 间距组件 -->
    <r-space direction="vertical">
      <r-button>按钮 1</r-button>
      <r-button>按钮 2</r-button>
    </r-space>
    
    <!-- 消息提示 -->
    <r-button @click="showMessage">显示消息</r-button>
  </div>
</template>

<script setup lang="ts">
import { RButton, RSpace, MessagePlugin } from '@rigol/rdesign'

const handleClick = () => {
  console.log('按钮被点击')
}

const showMessage = () => {
  MessagePlugin.success('操作成功！')
  MessagePlugin.error('操作失败！')
  MessagePlugin.warning('警告信息')
  MessagePlugin.info('提示信息')
}
</script>
```

**表单组件示例**

```vue
<template>
  <r-form :data="formData" @submit="onSubmit">
    <r-form-item label="用户名" name="username">
      <r-input v-model="formData.username" placeholder="请输入用户名" />
    </r-form-item>
    
    <r-form-item label="邮箱" name="email">
      <r-input v-model="formData.email" type="email" placeholder="请输入邮箱" />
    </r-form-item>
    
    <r-form-item>
      <r-button type="submit" theme="primary">提交</r-button>
    </r-form-item>
  </r-form>
</template>

<script setup lang="ts">
import { reactive } from 'vue'
import { RForm, RFormItem, RInput, RButton } from '@rigol/rdesign'

const formData = reactive({
  username: '',
  email: ''
})

const onSubmit = () => {
  console.log('表单数据:', formData)
}
</script>
```

### 国际化（i18n）

项目使用 Vue I18n 实现中英文双语支持，语言切换由平台统一管控。

**1. 在 main.ts 中初始化**

```typescript
import { createApp } from 'vue'
import RigolUVAPI, { setupI18n } from '@rigol/uv-api'
import App from '@/App.vue'
import messages from '@/locale'

const app = createApp(App)

// 使用 setupI18n 初始化国际化
app.use(setupI18n({
  messages
}))

app.use(RigolUVAPI, {
  appId: import.meta.env.VITE_APP_ID,
})
```

**2. 在 App.vue 中使用 ConfigProvider 包裹**

```vue
<template>
  <r-config-provider :global-config="globalConfig">
    <router-view />
  </r-config-provider>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { merge } from 'lodash-es'
import { RConfigProvider, locale as rdesignLocale, type GlobalConfigProvider } from '@rigol/rdesign'

const { locale } = useI18n()

const globalConfig = computed<GlobalConfigProvider>(() => {
  return merge(
    {},
    rdesignLocale[locale.value.replace('-', '_') as keyof typeof rdesignLocale]
  ) as unknown as GlobalConfigProvider
})
</script>
```

**3. 在组件中使用翻译**

```vue
<template>
  <div>
    <h1>{{ t('title.welcome') }}</h1>
    <p>{{ t('message.languageTips') }}</p>
  </div>
</template>

<script setup lang="ts">
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
</script>
```

**注意**: 语言切换由 UVerse 平台统一管控，应用内无需实现语言切换功能。

**添加新翻译**

1. 在 `src/locale/zh-CN.ts` 中添加中文翻译：

```typescript
export default {
  demoHub: {
    title: 'uvapi 示例集合',
    subtitle: 'UVerse 平台核心能力演示',
    basicGroup: '基础示例',
    advancedGroup: '综合示例',
    menu: {
      action: 'Action 多类型参数',
      attributes: 'Attributes 状态推送',
      notice: 'Notice 平台通知',
      logging: 'Logging 日志',
      pyvisa: 'PyVISA SCPI',
      flatness: '平坦度测试 + 数据库'
    }
  }
}
```

2. 在 `src/locale/en-US.ts` 中添加对应的英文翻译。

**注意**: 实际部署在 UVerse 平台时，语言切换由启动器控制。

### 主题系统

项目使用 CSS 变量实现深色和浅色双主题支持，主题切换由平台统一管控。

只需要在 `main.ts` 中注册 `RigolUVAPI` 插件即可，应用会自动跟随平台主题，在 `<html>` 标签上添加 `theme-mode` 属性：

```typescript
// main.ts
import RigolUVAPI from '@rigol/uv-api'

app.use(RigolUVAPI, {
  appId: import.meta.env.VITE_APP_ID,
})
```

**可用的 CSS 变量**

| 分类 | 变量名 | 用途 | 浅色主题 | 深色主题 |
|------|--------|------|---------|---------|
| 背景 | `--app-bg-color` | 页面背景 | `#f5f5f5` | `#1a1a1a` |
| | `--card-bg-start` | 卡片渐变起始 | `#ffffff` | `#2a2a2a` |
| | `--card-bg-end` | 卡片渐变结束 | `#fafafa` | `#252525` |
| | `--chart-panel-bg` | 图表面板背景 | `#e8e8e8` | `#3c3c3c` |
| 文字 | `--text-primary` | 主要文字 | `#1a1a1a` | `#ffffff` |
| | `--text-secondary` | 次要文字 | `#666666` | `#999999` |
| | `--text-info-value` | 信息值文字 | `#333333` | `#e0e0e0` |
| | `--text-accent` | 强调色 | `#0052d9` | `#66b3ff` |
| 边框 | `--border-primary` | 主边框 | `#e0e0e0` | `#3a3a3a` |
| | `--border-divider` | 分割线 | `#d0d0d0` | `#4a4a4a` |
| 表格 | `--table-bg` | 表格背景 | `#ffffff` | `#2a2a2a` |
| | `--table-header-bg` | 表头背景 | `#f5f5f5` | `#3a3a3a` |
| | `--table-row-hover` | 行悬停背景 | `#f0f0f0` | `#333333` |
| | `--table-border` | 表格边框 | `#e0e0e0` | `#3a3a3a` |
| 信息项 | `--info-item-bg` | 信息项背景 | `rgba(0,0,0,0.03)` | `rgba(255,255,255,0.03)` |
| | `--info-item-hover-bg` | 信息项悬停 | `rgba(0,0,0,0.06)` | `rgba(255,255,255,0.06)` |
| 阴影 | `--shadow-sm` | 小阴影 | `0 4px 8px rgba(0,0,0,0.08)` | `0 4px 8px rgba(0,0,0,0.1)` |
| | `--shadow-md` | 中阴影 | `0 4px 12px rgba(0,0,0,0.1)` | `0 4px 12px rgba(0,0,0,0.3)` |
| | `--shadow-lg` | 大阴影 | `0 6px 20px rgba(0,0,0,0.15)` | `0 6px 20px rgba(0,0,0,0.4)` |

**定义主题变量**

在 `src/styles/` 目录下定义主题变量：

- `theme-light.less` - 浅色主题变量（定义在 `:root` 选择器中，作为默认值）
- `theme-dark.less` - 深色主题变量（定义在 `[theme-mode='dark']` 选择器中）

```less
// theme-light.less - 浅色主题（默认）
:root {
  --app-bg-color: #f5f5f5;
  --text-primary: #1a1a1a;
  --my-custom-color: #0052d9;
}

// theme-dark.less - 深色主题
[theme-mode='dark'] {
  --app-bg-color: #1a1a1a;
  --text-primary: #ffffff;
  --my-custom-color: #66b3ff;
}
```

**在组件中使用主题变量**

```vue
<style lang="less" scoped>
.my-component {
  background-color: var(--app-bg-color);
  color: var(--text-primary);
}

.my-card {
  background: linear-gradient(135deg, var(--card-bg-start) 0%, var(--card-bg-end) 100%);
  border: 1px solid var(--border-primary);
}
</style>
```

**注意**: 主题切换由 UVerse 平台统一管控，应用内无需实现主题切换功能。

### 自动生成 API 客户端

当后端 API 变更时，需要重新生成前端客户端代码。

**生成步骤：**

1. 确保后端代码已更新
2. 在项目根目录运行：

```bash
uvpkg stub
```

3. 自动生成的文件：
   - `frontend/src/stub/self/actions.ts` - RESTful API 客户端
   - `frontend/src/stub/self/attributes.ts` - WebSocket 属性客户端

**注意**: 不要手动编辑 `stub/` 目录下的文件，它们会在下次运行 `uvpkg stub` 时被覆盖。

## 代码规范

### ESLint 配置

项目使用 ESLint 9 的 Flat Config 格式，配置文件为 `eslint.config.ts`。

**主要规则：**
- ✅ 禁止使用分号（`semi: never`）
- ✅ 强制使用单引号（`quotes: single`）
- ✅ 强制使用 LF 换行符（`linebreak-style: unix`）
- ✅ 允许以下划线开头的未使用变量
- ✅ 允许空的 catch 块
- ✅ 允许使用 any 类型

**运行 ESLint：**

```bash
# 检查并自动修复
npm run lint

# 仅检查不修复
npx eslint .
```

### Prettier 配置

Prettier 配置文件为 `.prettierrc.json`。

**配置项：**
- 不使用分号（`semi: false`）
- 使用单引号（`singleQuote: true`）
- 使用 LF 换行符（`endOfLine: lf`）
- 行宽限制 100 字符（`printWidth: 100`）
- 不使用尾随逗号（`trailingComma: none`）

**运行 Prettier：**

```bash
# 格式化代码
npm run format

# 检查格式（不修改）
npx prettier --check src/
```

### TypeScript 类型检查

```bash
# 运行类型检查
npm run type-check
```

## npm 脚本

| 脚本 | 说明 |
|------|------|
| `npm run dev` | 启动开发服务器 |
| `npm run build` | 类型检查 + 生产构建 |
| `npm run preview` | 预览生产构建 |
| `npm run build-only` | 仅构建（不检查类型） |
| `npm run type-check` | TypeScript 类型检查 |
| `npm run lint` | ESLint 检查并修复 |
| `npm run format` | Prettier 格式化 |

## 常见问题

### 前端无法连接后端

**问题**: 调用 API 时出现网络错误或 CORS 错误。

**解决方案**:
1. 确保后端服务正在运行（`uvpkg run dev`）
2. 检查后端端口是否正确（默认 9898）
3. 确认 `.env` 文件中的 `VITE_APP_ID` 正确
4. 查看浏览器控制台的详细错误信息

### WebSocket 连接失败

**问题**: 属性订阅不工作，WebSocket 连接失败。

**解决方案**:
1. 确认后端已启动且 WebSocket 服务可用
2. 检查 `app_config.toml` 中的配置
3. 在浏览器开发者工具的 Network 面板查看 WS 连接状态

### TypeScript 类型错误

**问题**: 构建时出现类型错误。

**解决方案**:
1. 运行类型检查查看详细错误：`npm run type-check`
2. 检查自动生成的 stub 文件是否是最新的：`uvpkg stub`
3. 确保所有依赖已正确安装：`npm install`

### 构建失败

**问题**: `npm run build` 失败。

**解决方案**:
1. 清理 node_modules 并重新安装：
   ```bash
   rm -rf node_modules package-lock.json
   npm install
   ```
2. 清理构建缓存：`rm -rf dist`
3. 检查是否有 TypeScript 类型错误：`npm run type-check`

## 开发最佳实践

### 1. 组件开发

- 使用 Composition API（`<script setup>`）
- 为组件添加 TypeScript 类型
- 保持组件职责单一
- 使用 props 和 emits 进行父子组件通信

### 2. API 调用

- 使用自动生成的 API 客户端
- 添加适当的错误处理
- 使用 async/await 处理异步操作
- 避免在组件中直接写 API URL

### 3. 状态管理

- 简单状态使用 Vue 3 的 `reactive` 和 `ref`
- 属性订阅使用自动生成的 `useXxx()` 钩子
- WebSocket 属性自动响应式，无需手动管理

### 4. 样式编写

- 优先使用 RIGOL Design 组件的内置样式
- 使用 scoped 样式避免全局污染
- 使用 CSS 变量而不是硬编码颜色值
- 确保在深色和浅色主题下都测试过样式

### 5. 性能优化

- 使用路由懒加载（`() => import()`）
- 避免在模板中使用复杂计算，使用 `computed`
- 合理使用 `v-if` 和 `v-show`
- 大列表使用虚拟滚动

## 相关文档

### 官方文档
- [Vue 3 文档](https://vuejs.org/) - Vue.js 官方文档
- [Vite 文档](https://vite.dev/) - Vite 构建工具文档
- [TypeScript 文档](https://www.typescriptlang.org/) - TypeScript 官方文档
- [Vue Router 文档](https://router.vuejs.org/) - Vue Router 官方文档
- [Vue I18n 文档](https://vue-i18n.intlify.dev/) - Vue I18n 国际化文档
- [ECharts 文档](https://echarts.apache.org/) - ECharts 图表库文档
- [TDesign Vue Next](https://tdesign.tencent.com/vue-next/overview) - TDesign 组件库文档

### 项目文档
- [项目根 README.md](../README.md) - 完整项目文档

## 许可证

Copyright © 2026 RIGOL Technology

---

**开发者**: RIGOL Technology  
**技术栈**: Vue 3.5.18 + TypeScript 5.8 + Vite 7.0.6 + RIGOL Design 0.1.19 + UV-API 0.1.5
