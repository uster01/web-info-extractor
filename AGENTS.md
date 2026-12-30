# AGENTS.md — web-info-extractor

## 项目目标与主要功能

构建一个轻量的 Python 命令行工具：输入一个网页 URL，输出网页标题、页面中有效超链接的绝对 URL 列表，以及去重后的链接数量。

- 使用 `requests` 获取网页 HTML，设置合理的请求超时。
- 使用 `beautifulsoup4` 解析 HTML。
- 缺少 `<title>` 时标题返回空字符串；相对链接转换为绝对 URL，仅保留 HTTP/HTTPS；按首次出现顺序去重。
- 对 HTTP 请求失败提供合理异常处理，并正确处理无有效链接的页面。

## 开发工具

- Python 3.13+、uv（环境与依赖管理，`pyproject.toml` + `uv.lock`）
- pytest、pytest-cov（自动化测试与覆盖率）
- Ruff（静态检查与格式化）、pre-commit（提交前检查）

## 实际项目结构

```text
src/web_info_extractor/
├── __init__.py     # 包入口与公开接口
├── __main__.py     # python -m web_info_extractor 模块入口
├── parser.py       # parse_html：HTML 标题与绝对链接解析
├── extractor.py    # WebInfoExtractor、ExtractionError、format_result
└── cli.py          # main：命令行参数、输出与错误退出码
tests/
├── test_parser.py
├── test_extractor.py
└── test_cli.py
```

核心业务代码 109 行（含文档字符串与空行），不超过 150 行；依赖 `requests`、`beautifulsoup4`。

## 编码规范

- 遵循 Ruff 默认格式（行宽 88，`select = ["E4", "E7", "E9", "F"]`）。
- HTML 解析与 HTTP 请求分离，HTTP 请求必须设置超时并捕获 `requests.RequestException`。
- 不添加与需求无关的功能，不使用 `# pragma: no cover` 或覆盖率排除配置。

## 测试与覆盖率要求

- 所有测试使用 Fake 会话/响应，不得依赖真实网站的可访问性。
- 必须覆盖正常页面、缺少标题、无有效链接、相对与重复链接、HTTP 请求失败等场景。
- 业务代码语句覆盖率 **100%**，分支覆盖率 **至少 50%**，且包含有意义的条件分支。
- 当前实测：9 个测试通过；语句覆盖率 100%（61/61），分支覆盖率 100%（8/8），无未覆盖分支。

运行命令：

```bash
uv sync --all-groups
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

## 代码质量与提交前检查

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit install
uv run pre-commit run --all-files
```

`pre-commit` 在 Git 提交前自动执行 `ruff-check` 和 `ruff-format`，必须全部通过后再提交。

## 对 Coding Agent 的要求

- 仅实现上述指定功能，不擅自扩展 GUI、Web 服务或复杂 CLI 框架。
- 修改后如实汇报改动、测试结果与覆盖率情况，由开发者人工复核后再提交。
