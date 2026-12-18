# CSV 转 SQLite

这是一个 Python 练习项目，可以读取 CSV 文件、根据数据推断列类型，并将数据导入 SQLite 数据库。

## 使用方法

调用函数时，提供 CSV 文件路径、数据库文件路径和表名：

```python
csv_to_table("sample.csv", "example.db", "users")
```