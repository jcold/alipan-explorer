# 阿里云盘目录导出工具

用于导出阿里云盘指定目录的文件结构，并统计文件大小信息。

## 功能

- 导出阿里云盘指定目录下的所有文件信息（JSON Lines 格式）
- 统计文件总大小，区分视频文件和非视频文件
- 支持批量处理多个目录

## 安装

1. 创建虚拟环境：
```bash
make venv
```

2. 安装依赖：
```bash
make shell
pip install -r requirements.txt
```

## 使用方法

### 导出目录结构

修改 `main.py` 中的 `start_paths` 列表，指定要导出的目录路径，然后运行：

```bash
make run
```

导出的文件会保存在 `output/` 目录下，文件名格式为 `dir_<路径>_<日期时间>.txt`。

### 统计文件大小

分析导出的文件，统计总大小、视频文件大小等信息：

```bash
make count-size FILE=output/dir_07饮食_20251125-1430.txt
```

## 主要命令

- `make venv` - 创建 Python 虚拟环境
- `make shell` - 进入虚拟环境
- `make run` - 运行主程序导出目录结构
- `make count-size FILE=<文件路径>` - 统计文件大小
- `make export-requirements` - 导出依赖列表

## 输出格式

导出的文件为 JSON Lines 格式，每行一个 JSON 对象，包含：
- `id`: 文件序号
- `full_path`: 完整路径
- `file_id`: 文件 ID
- `file_size`: 文件大小（字节）
- `content_hash_name`: 内容哈希算法名称
- `content_hash`: 内容哈希值

