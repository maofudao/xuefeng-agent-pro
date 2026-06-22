# Changelog

## [1.0.0] - 2026-06-22

### Added
- 桌面应用：基于 pywebview 的独立窗口，PyInstaller 打包为单个 .exe
- 3 路并发 MiMo 搜索：验证 DB 学校 + 补全最新数据 + 行业趋势
- 流式格式渲染：分隔线、编号、列表实时正确显示
- 供应商预设系统：17 家 AI 供应商一键切换
- 导出对话功能
- Apple 风格 UI：毛玻璃效果、暗色模式、圆角设计
- 位次正则支持"万"单位（如"1.3万"）
- 双语 README（中文 + 英文）

### Fixed
- 修复 `rank>100` 排除顶尖学校数据
- 修复 `query_db` 列名与数据库表结构不匹配（`school` → `school_name`）
- 修复 score 回退查询冲稳保范围重叠
- 修复裸 `except` 吞掉所有异常
- 修复位次正则误匹配分数
- 修复 gz 解压无错误处理

### Changed
- 系统提示词恢复为原版详细规则（数据铁律、专业过滤铁律、5步回答结构）
- 联网搜索从 Tavily + 百度爬虫迁移到 MiMo 内置搜索
- 数据库解压到用户目录（`%APPDATA%/雪峰Agent/`），支持持久化

## [0.1.0] - Original

- 基于 [xuefeng-agent](https://github.com/ziqihe10-droid/xuefeng-agent) 的初始版本
