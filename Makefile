.PHONY: venv shell help export-requirements

# Python 虚拟环境目录
VENV_DIR := .venv
PYTHON := python3

help:
	@echo "可用的命令:"
	@echo "  make venv    - 创建 Python 虚拟环境"
	@echo "  make shell   - 进入已激活虚拟环境的 shell"
	@echo "  make export-requirements - 导出 requirements.txt"

# 初始化 Python 虚拟环境
venv:
	@if [ -d "$(VENV_DIR)" ]; then \
		echo "虚拟环境已存在: $(VENV_DIR)"; \
	else \
		echo "正在创建 Python 虚拟环境..."; \
		$(PYTHON) -m venv $(VENV_DIR); \
		echo "虚拟环境创建成功: $(VENV_DIR)"; \
		echo "使用 'make shell' 进入虚拟环境"; \
	fi

must-venv:
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo "错误: 虚拟环境不存在，请先运行 'make venv'"; \
		exit 1; \
	fi

# 进入虚拟环境（启动一个新的已激活虚拟环境的 shell）
shell: must-venv
	@source $(VENV_DIR)/bin/activate

export-requirements: must-venv
	@$(VENV_DIR)/bin/pip freeze > requirements.txt

run: must-venv
	@$(VENV_DIR)/bin/python main.py

count-size: must-venv
	@if [ -z "$(FILE)" ]; then \
		echo "错误: 请指定文件路径"; \
		echo "用法: make count-size FILE=<文件路径>"; \
		echo "示例: make count-size FILE=output/dir_20251125-1430.txt"; \
		exit 1; \
	fi
	@$(VENV_DIR)/bin/python calc_size.py $(FILE)