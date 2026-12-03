# pairwise-archive-extract-preview

## 领域

应用开发

## 主题

压缩包预览与解压

## 说明

目录按分页解析、文件名按编码探测、路径按根目录约束。

## 目录

- `desktop/__init__.py`
- `desktop/archpreview.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_archpreview.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
