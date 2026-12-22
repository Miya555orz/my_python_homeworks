# *************************************************************************
# 文件名称: asgi.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: Django 项目的 ASGI 异步部署入口，对外暴露 application 对象。
# 修改记录:
#   2026-12-14 郑心而 1.0 项目初始化生成
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》补充中文注释
# *************************************************************************

import os

from django.core.asgi import get_asgi_application

# 指定 Django 默认配置文件模块
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Blog.settings")

# 构建供 ASGI 异步服务器调用的应用实例
application = get_asgi_application()
