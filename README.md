# web-info-extractor

输入一个网页 URL，提取网页标题、页面中有效超链接的绝对 URL 列表以及去重后的链接数量。

## 功能

- 使用 `requests` 获取 HTML，设置超时并捕获请求异常。
- 使用 `beautifulsoup4` 提取 `<title>` 文本，缺失时返回空字符串。
- 将相对链接按页面 URL 转换为绝对 URL，仅保留 HTTP/HTTPS 链接。
- 按首次出现顺序对链接去重，并输出去重后的数量。
- 提供命令行入口 `web-info-extractor`、`python -m web_info_extractor` 与可复用的 Python API。

## 安装

需要 Python 3.13+ 和 [uv](https://docs.astral.sh/uv/)。

```bash
uv sync --all-groups
```

## 使用示例

```bash
uv run web-info-extractor https://example.com/ --timeout 10
# 或等价的模块入口
uv run python -m web_info_extractor https://example.com/ --timeout 10
```

若 `https://example.com/` 的 HTML 为：

```html
<html>
  <head><title>Example Page</title></head>
  <body>
    <a href="/docs">Documentation</a>
    <a href="https://example.com/about">About</a>
    <a href="/docs">Documentation</a>
  </body>
</html>
```

终端输出：

```text
Title: Example Page
Links: 2
- https://example.com/docs
- https://example.com/about
```

抓取失败（超时、4xx/5xx 等）时错误信息输出到标准错误，返回退出码 `1`。

Python API：

```python
from web_info_extractor import WebInfoExtractor, format_result

result = WebInfoExtractor(timeout=10.0).extract("https://example.com/")
print(format_result(result))
```

## 开发与测试

所有测试均使用伪造会话/响应，不访问真实网站：

```bash
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

质量检查：

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit install
uv run pre-commit run --all-files
```

## 项目结构

```text
src/web_info_extractor/
├── __init__.py     # 公开接口
├── __main__.py     # python -m 模块入口
├── parser.py       # HTML 解析函数 parse_html
├── extractor.py    # 获取与提取类 WebInfoExtractor、结果格式化
└── cli.py          # 命令行入口
tests/              # pytest 离线测试
```
