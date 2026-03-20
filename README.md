# Melony AI Chat App

一个基于 Streamlit 的自定义 AI 聊天应用，支持个性化 AI 角色设置和会话管理。

## 功能特性

- **个性化 AI 角色**：自定义 AI 的姓名、专业和性格特征
- **实时流式对话**：使用 DeepSeek API 进行流式聊天响应
- **会话管理**：新建、保存、加载和删除聊天会话
- **历史记录**：自动保存会话数据到本地 JSON 文件
- **响应式界面**：基于 Streamlit 的现代化 Web 界面

## 技术栈

- **前端框架**：Streamlit
- **AI 服务**：DeepSeek API
- **编程语言**：Python 3.13+
- **数据存储**：本地 JSON 文件

## 安装和运行

### 环境要求

- Python 3.13 或更高版本
- pip 包管理器

### 安装依赖

```bash
pip install streamlit openai
```

### 配置环境变量

设置 DeepSeek API 密钥：

```bash
export DEEPSEEK_API_KEY="your_api_key_here"
```

### 运行应用

```bash
streamlit run index.py
```

应用将在浏览器中自动打开，默认端口为 8501。

## 项目结构

```
python/
├── index.py              # 主应用文件
├── README.md             # 项目说明文档
├── .gitignore            # Git 忽略文件
├── resources/            # 资源文件目录
│   └── logo.png          # 应用 logo
└── sessions/             # 会话数据存储目录（运行时自动创建）
    └── *.json            # 会话数据文件
```

## 使用说明

1. **启动应用**：运行 `streamlit run index.py`
2. **设置 AI 角色**：在侧边栏的 "AI信息" 部分自定义姓名、专业和性格
3. **开始对话**：在聊天输入框中输入消息
4. **管理会话**：
   - 点击 "新建会话" 创建新对话
   - 历史会话会显示在侧边栏，可点击加载
   - 点击删除按钮可移除会话

## 开发说明

### 主要文件说明

- `index.py`：包含所有应用逻辑，包括 UI 渲染、API 调用和数据管理

### 自定义配置

- 修改 `st.set_page_config()` 中的页面设置
- 调整 `system_prompt` 模板来自定义 AI 行为
- 修改 `client` 初始化参数来切换不同的 AI 服务

## 许可证

本项目仅供学习和个人使用。

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目。