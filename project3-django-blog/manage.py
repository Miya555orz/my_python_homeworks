#!/usr/bin/env python
# *************************************************************************
# 文件名称: manage.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: Django 命令行管理工具入口，用于启动服务、迁移数据库与运行测试。
# 主要函数:
#   1. main - 加载配置并执行命令行子命令
# 修改记录:
#   2026-12-14 郑心而 1.0 项目初始化生成
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释
# *************************************************************************

import os
import sys


def main() -> None:
    """函数名称: main
    功能描述: 设置 Django 配置模块环境变量并分发命令行管理指令。
    输入参数: 无（通过 sys.argv 接收命令行参数）
    返回值: 无
    """
    # 设置默认配置模块为 Blog.settings
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Blog.settings")

    # 动态导入 Django 管理执行器；未安装时给出清晰提示
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "未检测到 Django，请确认已激活对应虚拟环境并安装依赖。"
        ) from exc

    # 执行用户传入的管理命令（如 runserver / test / migrate）
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
