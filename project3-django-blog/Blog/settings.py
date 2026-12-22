# *************************************************************************
# 文件名称: settings.py
# 作者: 郑心而 (2025300053)
# 版本: 1.1
# 日期: 2026-12-22
# 功能描述: Django 博客项目的全局配置，包含应用注册、中间件、模板、SQLite
#           数据库、中文本地化及登录重定向地址。
# 修改记录:
#   2026-12-14 郑心而 1.0 项目初始化并配置中文/时区/登录跳转
#   2026-12-22 郑心而 1.1 按《软件编程规范总则》将注释统一改为中文
# *************************************************************************

from pathlib import Path

# 项目根目录路径（用于拼接 SQLite 数据库文件等相对路径）
BASE_DIR = Path(__file__).resolve().parent.parent

# 开发环境安全密钥（仅限本地课程演示，生产环境必须通过环境变量注入）
SECRET_KEY = (
    "django-insecure-#=a8(e6r5x5l=$t&pa+4t#b220gu1#m5%up5su5$y=*3$8_b#o"
)

# 开发调试模式开关（本地演示开启，上线必须关闭）
DEBUG = True

# 允许访问的主机名列表
ALLOWED_HOSTS = []

# 已注册的应用列表：自定义 blogs 应用置于首位
INSTALLED_APPS = [
    "blogs",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

# HTTP 请求处理中间件流水线（含会话、CSRF 校验与用户认证）
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# 根 URL 分发模块路径
ROOT_URLCONF = "Blog.urls"

# 模板引擎配置：自动扫描各应用下的 templates/ 目录
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# WSGI 入口对象路径
WSGI_APPLICATION = "Blog.wsgi.application"

# 数据库配置：使用本地 SQLite 文件 db.sqlite3
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# 用户密码强度校验规则列表
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "MinimumLengthValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "CommonPasswordValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "NumericPasswordValidator"
        ),
    },
]

# 国际化与时区设置：简体中文 + 上海时区
LANGUAGE_CODE = "zh-hans"
TIME_ZONE = "Asia/Shanghai"
USE_I18N = True
USE_TZ = True

# 静态资源访问前缀（CSS / JS / 头像等）
STATIC_URL = "static/"

# 登录与退出后的默认重定向路由名
LOGIN_URL = "blogs:login"
LOGIN_REDIRECT_URL = "blogs:index"
LOGOUT_REDIRECT_URL = "blogs:index"

# 模型默认主键类型：64 位自增整数
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
