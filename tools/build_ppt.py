# -*- coding: utf-8 -*-
"""生成玉衡参赛 PPT（12 页，深蓝+玉青+金）。"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# 配色
BG = RGBColor(0x0B, 0x1E, 0x3A)      # 深蓝底
BG2 = RGBColor(0x12, 0x29, 0x4D)     # 稍浅
JADE = RGBColor(0x2E, 0xC4, 0xB6)    # 玉青
GOLD = RGBColor(0xD4, 0xA2, 0x4E)    # 金
WHITE = RGBColor(0xF5, 0xF7, 0xFA)
GREY = RGBColor(0xB8, 0xC4, 0xD0)
FONT = "Microsoft YaHei"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def new_slide():
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb = BG; r.line.fill.background()
    return s


def txbox(s, l, t, w, h, text, size, color, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = FONT
    return tb


def bullets(s, l, t, w, h, items, size=18, color=WHITE, gap=10):
    tb = s.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        r = p.add_run(); r.text = it
        r.font.size = Pt(size); r.font.color.rgb = color; r.font.name = FONT
    return tb


def bar(s, l, t, w, h, color):
    r = s.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = color; r.line.fill.background()
    return r


def footer(s, n):
    txbox(s, 0.6, 7.05, 8, 0.3, "玉衡 Yuheng · 治理闭环引擎 · 华为云码道开发", 10, GREY)
    txbox(s, 11.8, 7.05, 1, 0.3, f"{n}/12", 10, GREY, align=PP_ALIGN.RIGHT)


# 1 封面
s = new_slide()
bar(s, 0, 0, 0.18, 7.5, JADE)
txbox(s, 1.2, 2.2, 11, 1.3, "玉衡 Yuheng", 60, WHITE, bold=True)
txbox(s, 1.2, 3.6, 11, 0.8, "治理闭环引擎 · 让智能体持续做对、每一步可查", 24, JADE)
txbox(s, 1.2, 4.7, 11, 0.5, "真值账本 · 哈希锁档 · 审计链 · 记忆网关 · 治理围栏", 18, GOLD)
txbox(s, 1.2, 6.2, 11, 0.4, "2026 华为开发者大赛·智能体创新赛 · 元极恒一队 · 华为云码道开发", 14, GREY)

# 2 一句话
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "一句话", 34, JADE, bold=True)
bar(s, 1.0, 1.65, 2.2, 0.06, GOLD)
txbox(s, 1.0, 2.3, 11.3, 2.2,
      "当「会做一件事」的智能体越来越多，真正稀缺的是「一直做、持续做对、每一步可查」的体系。",
      26, WHITE)
txbox(s, 1.0, 4.6, 11.3, 1.0,
      "玉衡把一套在真实体系中数月实跑的治理闭环，提炼成五个模块、零依赖、十分钟可跑通的开源内核。",
      18, GREY)
bar(s, 1.0, 6.0, 11.3, 0.08, JADE)
txbox(s, 1.0, 6.2, 11.3, 0.5, "模型决定上限，治理与系统决定能力能否变成持续生产力。", 18, GOLD)
footer(s, 2)

# 3 三问
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "为什么需要它", 34, JADE, bold=True)
bar(s, 1.0, 1.65, 2.2, 0.06, GOLD)
txbox(s, 1.0, 2.0, 11.3, 0.6, "单层框架回答「怎么做成一件事」，闭环体系回答「凭什么一直做对」。", 18, WHITE)
qs = [("①", "它能不能独立于任何一次会话，按节律持续运行？"),
      ("②", "它做的事，有没有一条可信记录，而不是散落在终端日志里？"),
      ("③", "它出了错，是靠人盯、靠人改提示词，还是体系自己发现、自己纠正？")]
for i, (n, q) in enumerate(qs):
    y = 3.0 + i * 1.2
    bar(s, 1.0, y, 0.1, 0.9, JADE)
    txbox(s, 1.3, y + 0.1, 0.8, 0.7, n, 28, GOLD, bold=True)
    txbox(s, 2.2, y + 0.15, 10, 0.7, q, 18, WHITE)
footer(s, 3)

# 4 五模块
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "五个模块 · 零依赖 · 十分钟跑通", 32, JADE, bold=True)
bar(s, 1.0, 1.6, 2.2, 0.06, GOLD)
rows = [("fence 治理围栏", "规则先行：红线内自治、明令禁止即拦、红线之上必升级"),
        ("gateway 记忆网关", "所有写入的唯一入口，读写分离"),
        ("ledger 真值账本", "只增不覆盖，事实/计划/推断分型，天然哈希链"),
        ("seal 哈希锁档", "资产入账即封存，漂移必被察觉"),
        ("audit 审计链", "谁、何时、依据什么、做了什么，全链可回溯")]
for i, (m, d) in enumerate(rows):
    y = 2.0 + i * 0.95
    bar(s, 1.0, y, 11.3, 0.85, BG2)
    txbox(s, 1.2, y + 0.15, 3.4, 0.55, m, 18, JADE, bold=True)
    txbox(s, 4.8, y + 0.15, 7.3, 0.55, d, 15, WHITE)
footer(s, 4)

# 5 六层闭环
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "六层闭环 · 没有一步悬空", 32, JADE, bold=True)
bar(s, 1.0, 1.6, 2.2, 0.06, GOLD)
txbox(s, 1.0, 1.9, 11.3, 0.5, "治理围栏在外，五层职能在内部循环，围绕一条可追踪路径运转。", 16, GREY)
loop = [("①", "自治内核", 1.4, 3.0), ("②", "内容产线", 4.8, 2.2), ("③", "真值库", 7.6, 3.0),
        ("④", "记忆网关", 4.8, 4.3), ("⑤", "内容产线→内核反馈", 7.6, 4.3)]
for n, name, x, y in loop:
    bar(s, x, y, 2.6, 0.95, BG2)
    txbox(s, x + 0.1, y + 0.18, 0.6, 0.6, n, 22, GOLD, bold=True)
    txbox(s, x + 0.7, y + 0.22, 1.9, 0.55, name, 14, WHITE)
txbox(s, 1.0, 6.1, 11.3, 0.5, "围栏（规则先行）→ 内核执行 ① → 产出回流 ② → 网关校验入真值库 ③ → 存证锁档 ④ → 发布反馈 ⑤", 13, JADE)
footer(s, 5)

# 6 技术亮点
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "技术亮点", 34, JADE, bold=True)
bar(s, 1.0, 1.65, 2.2, 0.06, GOLD)
hl = [("零第三方依赖", "Python 3.10+ 标准库即可跑全部功能与用例，易于嵌入任何智能体体系"),
      ("只增不覆盖", "账本与审计链无修改/删除接口，写错就写更正，历史永远可还原"),
      ("事实/计划/推断分型", "任何时刻可按型核查，计划不会伪装成事实"),
      ("哈希链内建", "账本与审计链每条携带前条哈希，改历史必断链")]
for i, (h, d) in enumerate(hl):
    y = 2.1 + i * 1.15
    bar(s, 1.0, y, 0.1, 0.95, GOLD)
    txbox(s, 1.3, y + 0.05, 4.2, 0.5, h, 19, JADE, bold=True)
    txbox(s, 1.3, y + 0.55, 10.8, 0.45, d, 14, WHITE)
footer(s, 6)

# 7 Demo
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "Demo 实跑 · 60 秒见证治理闭环", 32, JADE, bold=True)
bar(s, 1.0, 1.6, 2.2, 0.06, GOLD)
demo = [("ALLOWED", "日常写入 —— 放行", JADE), ("DENIED", "外部动作 —— 被围栏拦下", GOLD),
        ("ESCALATED", "发布动作 —— 升级待裁", GOLD), ("drifted: True", "改一字 —— 哈希漂移当场报警", RGBColor(0xE0, 0x5A, 0x5A))]
for i, (k, d, c) in enumerate(demo):
    y = 2.0 + i * 1.15
    bar(s, 1.0, y, 11.3, 0.95, BG2)
    txbox(s, 1.3, y + 0.2, 3.3, 0.55, k, 22, c, bold=True)
    txbox(s, 4.9, y + 0.22, 7.2, 0.55, d, 17, WHITE)
txbox(s, 1.0, 6.7, 11.3, 0.4, "账本 4 条 + 审计链 4 事件，双链重放全绿", 13, GREY)
footer(s, 7)

# 8 测试
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "10 个用例全过", 34, JADE, bold=True)
bar(s, 1.0, 1.65, 2.2, 0.06, GOLD)
txbox(s, 1.0, 2.0, 11.3, 0.5, "$ python3 -m unittest discover -s tests   →   Ran 10 tests ... OK", 16, WHITE)
tests = ["只增语义", "事实/计划/推断分型校验", "哈希链篡改检测", "更正不删史",
         "封存漂移报警", "围栏三裁决（放行/拦截/升级）", "网关放行/拦截/升级路径", "双链健康检查（账本+审计）"]
for i, t in enumerate(tests):
    col = i % 2; row = i // 2
    x = 1.0 + col * 5.9; y = 2.8 + row * 1.0
    bar(s, x, y, 5.5, 0.8, BG2)
    txbox(s, x + 0.2, y + 0.2, 5.1, 0.45, "✅ " + t, 15, WHITE)
footer(s, 8)

# 9 应用场景
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "应用场景", 34, JADE, bold=True)
bar(s, 1.0, 1.65, 2.2, 0.06, GOLD)
sc = [("智能体治理内核", "任何 Agent 循环（编排/规划/工具调用）都可套上玉衡五件套，与框架正交组合"),
      ("多智能体协同", "跨 Agent 记忆写入统一走网关，产出全链可审计，防错误经验污染下游"),
      ("长期运行体系", "常驻进程按节律轮转，真值账本+审计链支撑数月持续运行的记录可信")]
for i, (h, d) in enumerate(sc):
    y = 2.1 + i * 1.4
    bar(s, 1.0, y, 0.1, 1.15, JADE)
    txbox(s, 1.3, y + 0.05, 11, 0.5, h, 20, GOLD, bold=True)
    txbox(s, 1.3, y + 0.6, 10.8, 0.5, d, 15, WHITE)
footer(s, 9)

# 10 原创与合规
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "原创 · 码道开发 · MIT 开源", 32, JADE, bold=True)
bar(s, 1.0, 1.6, 2.2, 0.06, GOLD)
comp = ["原创作品，MIT 开源协议，未跨组别重复报名",
        "全程使用华为云码道（CodeArts Agent）作为核心 AI 编程工具",
        "零第三方依赖，代码/测试/文档均由码道生成",
        "诚实声明边界：治理内核非 Agent 框架；围栏是规则非模型判断",
        "哈希链单文件防篡改，抗抵赖需外锚（发布/公证/跨系统核对）"]
for i, c in enumerate(comp):
    y = 2.1 + i * 0.85
    txbox(s, 1.1, y, 0.5, 0.5, "◆", 16, GOLD)
    txbox(s, 1.6, y, 10.5, 0.6, c, 16, WHITE)
footer(s, 10)

# 11 团队与路线
s = new_slide()
txbox(s, 1.0, 0.9, 11, 0.7, "团队与路线", 34, JADE, bold=True)
bar(s, 1.0, 1.65, 2.2, 0.06, GOLD)
txbox(s, 1.0, 2.1, 5, 0.5, "团队", 22, GOLD, bold=True)
txbox(s, 1.0, 2.7, 5, 1.6, "元极恒一队\n2026 华为开发者大赛·智能体创新赛（南部赛区）\n智能体赛道 · 应用创新实践赛", 15, WHITE)
txbox(s, 7.0, 2.1, 5, 0.5, "路线", 22, GOLD, bold=True)
txbox(s, 7.0, 2.7, 5.5, 2.6, "v0.1.0 五模块治理内核（当前）\n→ v0.2 微内核嵌入与多框架适配\n→ v0.3 跨节点联邦治理与抗抵赖外锚\n→ v1.0 智能体治理标准实践", 15, WHITE)
txbox(s, 1.0, 5.6, 11.3, 0.5, "仓库：https://atomgit.com/zongyuangen/yuheng", 14, JADE)
footer(s, 11)

# 12 结尾
s = new_slide()
bar(s, 0, 0, 0.18, 7.5, JADE)
txbox(s, 1.2, 2.4, 11, 1.0, "在璇玑玉衡，以齐七政", 40, WHITE, bold=True)
txbox(s, 1.2, 3.6, 11, 0.7, "给智能体体系装上治理之衡，让自主运转时始终有衡可依、有账可查。", 22, JADE)
txbox(s, 1.2, 5.0, 11, 0.5, "玉衡 Yuheng · MIT 开源 · atomgit.com/zongyuangen/yuheng", 16, GOLD)
txbox(s, 1.2, 6.3, 11, 0.4, "2026 华为开发者大赛·智能体创新赛 · 元极恒一队", 13, GREY)

out = "docs/submission/PPT/玉衡-参赛PPT.pptx"
import os
os.makedirs(os.path.dirname(out), exist_ok=True)
prs.save(out)
print(f"PPT 生成: {out}, {len(prs.slides.__iter__.__self__._sldIdLst)} 页")