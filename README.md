# 雪峰Agent Pro

[English](README_EN.md) | ![License](https://img.shields.io/badge/license-AGPL--3.0-blue) ![Python](https://img.shields.io/badge/python-3.10+-green) ![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-lightgrey)

基于 AI 的高考志愿填报顾问，提供个性化冲稳保方案、院校推荐、就业分析。

> 本项目基于 [xuefeng-agent](https://github.com/ziqihe10-droid/xuefeng-agent) 迭代开发，在原有功能基础上增加了多项 Pro 特性。

![demo](demo-preview.gif)

## 功能特性

### 核心功能
- 智能志愿推荐：根据省份、位次、分数自动生成冲稳保方案
- 本地数据库查询：42 万条全国 31 省录取数据（2024 年）
- 联网搜索：MiMo 内置搜索引擎，自动获取最新分数线、院校信息、就业数据
- 多模型支持：DeepSeek、通义千问、智谱、Kimi、小米 MiMo 等 17 家供应商
- 两种模式：报考模式（专业规划）+ 娱乐模式（张雪峰风格对话）

### Pro 新增功能
- 桌面应用：基于 pywebview 的独立 .exe，双击即用，无需 Python 环境
- 3 路并发搜索：验证 DB 学校 + 补全最新数据 + 行业趋势，信息更全面
- 流式格式渲染：实时显示回复，分隔线、编号、列表正确渲染
- 供应商预设系统：一键切换 17 家 AI 供应商，自动填充配置
- 导出对话：一键复制对话内容为纯文本
- Apple 风格 UI：毛玻璃效果、暗色模式、圆角设计

### Bug 修复（相比原版）
- 修复 `rank>100` 排除顶尖学校数据的问题
- 修复 `query_db` 列名与数据库表结构不匹配的问题
- 修复 score 回退查询冲稳保范围重叠的问题
- 修复裸 `except` 吞掉所有异常的问题
- 修复位次正则误匹配分数的问题
- 修复 gz 解压无错误处理的问题

## 安装方式

### 方式一：下载 .exe（推荐）

1. 在 [Releases](../../releases) 页面下载最新版 `雪峰AgentPro.exe`
2. 双击运行，首次启动会自动解压数据库（约 2-3 秒）
3. 在 API 设置中填写你的 AI 供应商 Key

### 方式二：从源码运行

```bash
# 克隆项目
git clone https://github.com/ziqihe10-droid/xuefeng-agent-pro.git
cd xuefeng-agent-pro

# 安装依赖
pip install pywebview

# 运行桌面应用
python app.py
```

### 方式三：打包为 .exe

```bash
# 安装依赖
pip install pywebview pyinstaller

# 构建
python build_desktop.py

# 输出在 dist/雪峰AgentPro.exe
```

## 使用方法

1. 启动应用后，点击右上角 **API 设置**
2. 选择你的 AI 供应商（推荐 DeepSeek），填入 API Key
3. （可选）填入 MiMo 搜索 Key 以启用联网搜索
4. 在输入框中输入你的高考信息，例如：
   - "四川考生，理科，位次 12000，想学计算机"
   - "我是浙江的，630 分，物化生，想学电气自动化"
5. AI 会自动查询数据库并给出冲稳保方案

## 项目结构

```
xuefeng-agent-pro/
├── app.py                  # 桌面应用入口
├── server.py               # HTTP 服务器 + API
├── index.html              # 前端界面（单文件）
├── app.manifest            # Windows 清单文件
├── build_desktop.py        # 打包构建脚本
├── requirements-desktop.txt
├── admission_clean.db.gz   # 录取数据库（压缩）
├── favicon.ico             # 应用图标
├── img_suit.png            # 报考模式头像
├── img_scifi.png           # 娱乐模式头像
├── LICENSE
├── examples/
│   └── demo_conversation.md
└── tools/                  # 数据处理工具（开发者用）
    ├── clean_data.py
    └── rebuild_db.py
```

## 技术栈

- **后端**：Python 3.10+，纯标准库（sqlite3, http.server）
- **前端**：单文件 HTML + CSS + JS，无框架依赖
- **桌面**：pywebview（系统原生 WebView）
- **打包**：PyInstaller
- **数据库**：SQLite，42 万条全国录取数据

## 致谢

- 原项目：[xuefeng-agent](https://github.com/ziqihe10-droid/xuefeng-agent)
- AI 模型：DeepSeek、小米 MiMo 等
- 灵感来源：张雪峰老师的高考志愿填报方法论

## 许可证

[AGPL-3.0](LICENSE)
