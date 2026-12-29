# md-path-check

Find broken relative links and image paths before publishing Markdown.
Runs offline with Python 3.10+ and no third-party packages.

## Quick start

Download and extract the repository, then run from its directory:

```sh
python mdcheck.py README.md
python mdcheck.py .
python -m unittest -v
```

On Windows you can substitute `py` for `python`. Pass a single file or a directory
to scan recursively for `*.md`. Paths resolve relative to each document.

For example, if line 8 contains `![Logo](images/logo.png)` and the file is gone:

```text
README.md:8: missing images/logo.png
1 document(s), 1 missing target(s)
```

Exit codes: 0 for no missing targets, 1 for missing paths, 2 for input errors.
Use the directory command as a CI check in a Python environment.

## Scope

Handles common single-line inline links and images, percent-encoded spaces,
and angle-bracket destinations. Ignores URL schemes, root paths, queries,
fragments and simple inline or fenced code. It checks file existence only.
Reference links, nested brackets, escaped delimiters, HTML and complex code
blocks are outside this lightweight parser's scope.

## 中文说明

在项目目录运行 `python mdcheck.py .`，递归检查 Markdown 中的相对链接和图片。
工具会输出文件名、行号和缺失路径，不修改文件，也不联网。

[MIT license](LICENSE)
