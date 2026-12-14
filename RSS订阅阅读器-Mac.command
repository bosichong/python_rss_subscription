#!/bin/bash
# macOS 双击启动：自动切到脚本所在目录（配置/缓存为相对路径）
cd "$(dirname "$0")" || exit 1
python3 gui.py
