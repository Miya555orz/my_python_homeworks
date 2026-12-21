"""Management command to seed demo users and Miya555's migrated CNBlogs posts.

Usage:
    python manage.py seed_miya_blog
"""

import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from blogs.models import BlogPost

TZ = ZoneInfo("Asia/Shanghai")
FULL_JSON_PATH = Path(__file__).resolve().parents[2] / "data" / "cnblogs_full.json"

MIGRATED_POSTS = [
    {
        "title": "2026CCPC女赛游记",
        "date": "2026-11-02 01:19",
        "category": "算法与竞赛",
        "url": "https://www.cnblogs.com/Miya555/p/23516409",
        "text": (
            "省流：被 CCPC 新赛制一脚踢死了。我是图论手，@Good 是数学手，@Sue 是 DP 手。"
            "OI Wiki 好重啊，下次我不带了。\n\n"
            "10.30 Day -1：落地成都！和 @Sue 凌晨 4 点起来赶飞机，十分疲惫，在飞机上陷入了深度睡眠。"
            "落地之后 @Sue 的爸爸带我们吃了超正宗的成都火锅。\n\n"
            "赛后复盘：图论与基础数据结构手感在线，但中档构造题和 DP 状态转移的反应速度还不够快，"
            "后续寒假重点补非树形 DP、二分答案和组合数逆元，争取明年区域赛冲银冲金。"
        ),
    },
    {
        "title": "GPU systems学习笔记（二）存储器层次结构",
        "date": "2026-10-21 21:07",
        "category": "编程与计算机系统",
        "url": "https://www.cnblogs.com/Miya555/p/23392188",
        "text": (
            "参考阅读：《What Every Programmer Should Know About Memory》。\n\n"
            "1. 内存基础：CPU 的高速缓存（L1/L2/L3 Cache）通常采用 SRAM 实现，延迟低但成本高、面积大；"
            "主存通常采用 DRAM 实现，容量大但访问延迟高。长期来看，处理器算力的增长远快于 DRAM 访问延迟的改善，"
            "形成了经典的「内存墙（Memory Wall）」。\n\n"
            "2. 局部性原理：时间局部性（刚访问过的数据很快会再访问）与空间局部性（连续内存块按 Cache Line 一起加载）"
            "决定了矩阵乘法与推理引擎中访存合并（Coalesced Access）和 Tiling 优化的核心收益。"
        ),
    },
    {
        "title": "GPU systems 学习笔记（一）缓存与CPU执行机制",
        "date": "2026-10-20 11:35",
        "category": "编程与计算机系统",
        "url": "https://www.cnblogs.com/Miya555/p/23369860",
        "text": (
            "参考资料：CMU 15-213 与《深入理解计算机系统（CSAPP）》重点导读。\n\n"
            "Instruction Cache（指令缓存）缓存的是即将执行的机器指令。只有当所需指令块已在片内缓存中、"
            "Valid 位有效且 Tag 匹配时才发生 Cache Hit；取出的指令随后进入译码与乱序执行流水线。\n\n"
            "对比 CPU 与 GPU：CPU 用大片面积做分支预测、乱序执行和大容量缓存以压低单线程延迟；"
            "GPU 则把晶体管优先投入大量 ALU 与高带宽显存，依靠海量 Warp 零开销上下文切换来隐藏访存延迟。"
        ),
    },
    {
        "title": "图论基础复习（图存储、最小生成树、拓扑排序、最短路）",
        "date": "2026-10-04 17:14",
        "category": "算法与竞赛",
        "url": "https://www.cnblogs.com/Miya555/p/23198015",
        "text": (
            "一、图的基本性质：\n"
            "• 对于无向图，所有顶点度数之和 = 2 × 边数。\n"
            "• 对于有向图，所有顶点入度之和 = 出度之和 = 边数。\n"
            "• n 个顶点的连通图至少需要 n - 1 条边（树/链）。\n\n"
            "二、核心模板清单：\n"
            "1. 最小生成树（MST）：Kruskal（边排序 + 并查集 DSU）O(M log M)。\n"
            "2. 拓扑排序（Kahn 算法）：队列维护入度为 0 的点，可顺带判环与做 DAG 上 DP。\n"
            "3. 最短路：非负权图用堆优化 Dijkstra O((N+M) log N)，注意 long long 无穷大用 4e18 而非 0x3f3f3f3f。"
        ),
    },
    {
        "title": "FreeRTOS学习笔记",
        "date": "2026-07-25 16:41",
        "category": "嵌入式与机器人",
        "url": "https://www.cnblogs.com/Miya555/p/21915739",
        "text": (
            "来源：RoboMaster 电控培训与 STM32H723 轮腿机器人固件实践。\n\n"
            "中断（Interrupt）是单片机响应紧急异步事件的核心机制：当外设或 CAN 总线触发中断时，"
            "CPU 暂停当前任务、保存现场、跳转 ISR 执行关键逻辑，完成后恢复现场。\n\n"
            "在 FreeRTOS 中，高优先级任务（如 1 kHz IMU 姿态解算与 FOC 电机闭环控制）应与低优先级任务"
            "（如串口日志、裁判系统解包）合理分层，ISR 中只调用带 FromISR 后缀的 API 以避免阻塞调度器。"
        ),
    },
    {
        "title": "十八岁总结｜一杯水的温度",
        "date": "2026-06-17 20:49",
        "category": "随笔与成长",
        "url": "https://www.cnblogs.com/Miya555/p/20611422",
        "text": (
            "我和你一样，一样的坚强，一样全力以赴，追逐我的梦想。\n\n"
            "一年前的今天，我才刚刚走出高考考场。长久的焦虑和睡眠障碍耗尽了身体，"
            "可那时的我依然对未来怀有一百种想象。\n\n"
            "大一这一年在深圳大学人工智能学院经历了 RoboMaster 硬件画板、STM32 调车、"
            "重新拾起算法竞赛，也开始探索 AI Infra 与系统底层。一步一个脚印，继续往前走。"
        ),
    },
    {
        "title": "CRC校验原理及简易C++实现",
        "date": "2026-03-18 19:45",
        "category": "嵌入式与机器人",
        "url": "https://www.cnblogs.com/Miya555/p/19735511",
        "text": (
            "循环冗余校验（CRC）在 RoboMaster 串口与裁判系统通信协议中非常常见。\n\n"
            "核心步骤：\n"
            "1. 将生成多项式（例如 x^4 + x + 1）写成二进制系数 10011；\n"
            "2. 在原始数据末尾补 k 个 0；\n"
            "3. 将未处理数据的最高位 1 与生成多项式对齐，逐位异或（模 2 除法），重复直到余数长度小于生成多项式位数；\n"
            "4. 最终得到的余数即为 CRC 校验码，附加在数据帧尾部发送。"
        ),
    },
    {
        "title": "STM32主控芯片硬件设计总结",
        "date": "2025-10-14 19:16",
        "category": "硬件与模拟电路、PCB设计",
        "url": "https://www.cnblogs.com/Miya555/p/19141834",
        "text": (
            "在 RoboMaster 主控板 PCB 设计中，STM32 最小系统的稳定性直接决定整车可靠性：\n\n"
            "1. 晶振电路：HSE 高速晶振尽量靠近芯片引脚，下方铺完整地平面并做包地处理，避开高速信号线；\n"
            "2. 去耦电容：每个 VDD 引脚就近放置 100 nF 陶瓷去耦电容，VDDA 模拟电源加磁珠隔离；\n"
            "3. 电源与接口：24V 转 5V/3.3V 降压注意功率回路面积最小化，CAN 收发器预留 120 Ω 终端电阻与 TVS 防护。"
        ),
    },
]


class Command(BaseCommand):
    help = "Create demo accounts (miya superuser, kai regular user) and seed migrated CNBlogs posts."

    def handle(self, *args, **options) -> None:
        miya, created_miya = User.objects.get_or_create(
            username="miya",
            defaults={"email": "miya@szu.edu.cn", "is_staff": True, "is_superuser": True},
        )
        if created_miya:
            miya.set_password("MiyaBlog2026!")
            miya.save()

        kai, created_kai = User.objects.get_or_create(
            username="kai",
            defaults={"email": "kai@szu.edu.cn"},
        )
        if created_kai:
            kai.set_password("KaiDemo2026!")
            kai.save()

        added = 0
        updated = 0

        # Prefer full migrated CNBlogs articles from blogs/data/cnblogs_full.json when available
        if FULL_JSON_PATH.is_file():
            records = json.loads(FULL_JSON_PATH.read_text(encoding="utf-8"))
            for item in records:
                dt = datetime.fromisoformat(item["date_added"])
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=TZ)
                obj, created = BlogPost.objects.get_or_create(
                    title=item["title"],
                    owner=miya,
                    defaults={
                        "text": item["text"],
                        "category": item.get("category", "编程与计算机系统"),
                        "source_url": item.get("source_url", ""),
                        "date_added": dt,
                    },
                )
                if created:
                    added += 1
                elif len(item["text"]) > len(obj.text):
                    obj.text = item["text"]
                    obj.save(update_fields=["text"])
                    updated += 1
        else:
            for item in MIGRATED_POSTS:
                dt = datetime.strptime(item["date"], "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
                _, created = BlogPost.objects.get_or_create(
                    title=item["title"],
                    owner=miya,
                    defaults={
                        "text": item["text"],
                        "category": item["category"],
                        "source_url": item["url"],
                        "date_added": dt,
                    },
                )
                if created:
                    added += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: users=[miya (superuser), kai], added {added} posts, "
                f"upgraded {updated} to full text (total BlogPost count: {BlogPost.objects.count()})."
            )
        )
