# Contributing to XueFeng Agent Pro

感谢你对本项目的关注！

## 如何贡献

### 报告 Bug
- 使用 [Issue](../../issues/new?template=bug_report.md) 提交 Bug
- 请包含操作系统、Python 版本、复现步骤

### 功能建议
- 使用 [Issue](../../issues/new?template=feature_request.md) 提交建议

### 提交代码
1. Fork 本仓库
2. 创建你的分支：`git checkout -b feature/xxx`
3. 提交改动：`git commit -m "feat: add xxx"`
4. 推送到分支：`git push origin feature/xxx`
5. 创建 Pull Request

### Commit 规范
- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更新
- `style:` 代码格式调整
- `refactor:` 重构
- `perf:` 性能优化
- `test:` 测试相关

## 开发环境

```bash
git clone https://github.com/your-username/xuefeng-agent-pro.git
cd xuefeng-agent-pro
pip install pywebview
python app.py
```

## 数据库更新

如需更新录取数据，将新的 Excel 文件放入数据目录，运行：

```bash
python tools/rebuild_db.py
python tools/clean_data.py
```

然后将生成的 `admission_clean.db.gz` 提交到仓库。
