# 按列去重 CSV

## Quick start

This Python 3.8+ command-line tool keeps the first CSV row for each complete key, in input order. Rows with an empty key field are kept individually. It uses only the standard library.

```sh
python dedupe.py example.csv result.csv --key 站点 编号
```

The two key columns in this fictional dataset are station and record ID. The example keeps seven of nine rows. Compare the output with `expected.csv`. With your own CSV, substitute your column names after `--key`. Use a separate output path. A successful run replaces the file at that path.

## 中文用法

使用 Python 3.8 及以上版本，无需安装依赖。在本目录运行：

```sh
python dedupe.py example.csv result.csv --key 站点 编号
```

示例含 9 条虚构的读数记录。以上命令保留 7 条，去除 2 条重复记录；可将结果与 `expected.csv` 对照。仅按一列去重时，例如只比较编号，改用 `--key 编号`。列名中含空格时用引号括起。

多列组成一个键，所有键值都相同才算重复。保留首次出现的整行与原始顺序。只要有一个键为空或全为空白，该行就独立保留。非空键按文本逐字比较，区分大小写、前后空格和前导零。

输入为逗号分隔的 UTF-8 文件，可带 BOM，支持含逗号、双引号或换行的带引号字段。输出统一使用带 BOM 的 UTF-8，便于 Excel 识别中文。输出路径须与输入不同；成功时替换指定的输出文件，遇到表头、列数或编码错误会保留已有输出。
