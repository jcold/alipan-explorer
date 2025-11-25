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
	@echo "正在进入虚拟环境..."
	@echo "提示: 输入 'exit' 退出虚拟环境"	

# 进入虚拟环境（启动一个新的已激活虚拟环境的 shell）
shell: must-venv
	@source $(VENV_DIR)/bin/activate

export-requirements: must-venv
	@$(VENV_DIR)/bin/pip freeze > requirements.txt

run: must-venv
	@$(VENV_DIR)/bin/python main.py

size-07: must-venv
	@$(VENV_DIR)/bin/python calc_size.py output/dir_07饮食_20251124-2159.txt