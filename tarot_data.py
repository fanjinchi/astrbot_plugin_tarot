"""Tarot card data for a complete 78-card Rider-Waite-Smith deck."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TarotCard:
    """A single tarot card with upright and reversed meanings."""

    name_cn: str
    name_en: str
    arcana: str  # "major" or "minor"
    suit: str | None  # None for major arcana
    number: str
    upright_keywords: tuple[str, ...]
    reversed_keywords: tuple[str, ...]
    upright_meaning: str
    reversed_meaning: str


# ---------------------------------------------------------------------------
# Major Arcana (22 cards)
# ---------------------------------------------------------------------------
_MAJOR_RAW: list[tuple[str, str, str, tuple[str, ...], tuple[str, ...], str, str]] = [
    (
        "0",
        "愚者",
        "The Fool",
        ("新开始", "纯真", "自发性", "自由", "信任"),
        ("鲁莽", "天真", "逃避责任", "停滞", "轻率"),
        "代表一段充满信任与自由的新旅程，鼓励你以纯真的心迎接未知。",
        "提醒你别因天真或逃避而做出鲁莽决定，先看清脚下再迈步。",
    ),
    (
        "I",
        "魔术师",
        "The Magician",
        ("显化", "意志力", "技巧", "力量", "专注"),
        ("操控", "欺骗", "浪费才能", "分散", "诡计"),
        "你拥有显化所需的资源与意志，聚焦目标即可将想法化为现实。",
        "可能存在操控或才能被浪费，注意分散精力与欺骗。",
    ),
    (
        "II",
        "女祭司",
        "The High Priestess",
        ("直觉", "神秘", "内在智慧", "耐心", "潜意识"),
        ("压抑", "秘密", "失联", "表面化", "堵塞直觉"),
        "倾听内在直觉与潜意识，答案藏在静默与神秘之中。",
        "压抑直觉、回避真相，容易让自己与内在智慧失联。",
    ),
    (
        "III",
        "女皇",
        "The Empress",
        ("丰盛", "孕育", "滋养", "创造力", "感官"),
        ("依赖", "创意阻塞", "窒息", "忽视", "放纵"),
        "生命进入丰盛与孕育的阶段，善用创造力与感官滋养周遭。",
        "丰盛变成依赖或创意阻塞，警惕放纵与忽视。",
    ),
    (
        "IV",
        "皇帝",
        "The Emperor",
        ("权威", "结构", "稳定", "领导力", "纪律"),
        ("专制", "僵化", "支配", "不灵活", "控制欲"),
        "以权威与纪律建立稳定结构，领导力与规则带来安全感。",
        "控制欲过强或僵化固执，可能导致专制与不灵活。",
    ),
    (
        "V",
        "教皇",
        "The Hierophant",
        ("传统", "教导", "体制", "信仰", "遵循"),
        ("反叛", "教条", "虚伪", "限制", "非传统"),
        "传统、教导与信仰提供指引，适合学习体制内的智慧。",
        "反叛教条或虚伪限制，也可能因过度非传统而迷失。",
    ),
    (
        "VI",
        "恋人",
        "The Lovers",
        ("爱情", "选择", "结合", "和谐", "伙伴关系"),
        ("不和谐", "诱惑", "错位", "优柔寡断", "失衡"),
        "爱情、选择与和谐的能量出现，关系中的结合需要真心。",
        "不和谐、诱惑与优柔寡断让关系失衡，需要重新选择。",
    ),
    (
        "VII",
        "战车",
        "The Chariot",
        ("胜利", "意志力", "决心", "控制", "凯旋"),
        ("失控", "侵略", "失败", "迷失方向", "强迫"),
        "意志力与决心带来胜利，掌控方向即可凯旋前进。",
        "失控、侵略或迷失方向，强迫自己可能导致失败。",
    ),
    (
        "VIII",
        "力量",
        "Strength",
        ("勇气", "耐心", "同情", "内在力量", "温柔掌控"),
        ("自我怀疑", "软弱", "压倒", "残忍", "不安"),
        "以温柔而坚定的勇气面对挑战，内在力量胜过蛮力。",
        "自我怀疑或被压倒，内心不安可能转为软弱或残忍。",
    ),
    (
        "IX",
        "隐士",
        "The Hermit",
        ("内省", "独处", "智慧", "指引", "灵魂探索"),
        ("孤立", "孤独", "退缩", "逃避", "厌世"),
        "独处与内省带来智慧，灵魂的指引在安静中浮现。",
        "孤立与退缩变成逃避，过度孤独可能引向厌世。",
    ),
    (
        "X",
        "命运之轮",
        "Wheel of Fortune",
        ("周期", "命运", "变化", "机遇", "转折点"),
        ("厄运", "抗拒", "停滞", "重复", "挫折"),
        "命运的转折点到来，变化与机遇引导你进入新周期。",
        "抗拒变化或重复旧模式，厄运感来自不愿放手。",
    ),
    (
        "XI",
        "正义",
        "Justice",
        ("正义", "真理", "公平", "责任", "因果"),
        ("不公", "欺骗", "偏见", "回避", "失衡"),
        "正义、真理与因果需要被正视，公平的决定将带来平衡。",
        "不公、偏见与欺骗可能出现，回避责任只会让失衡加剧。",
    ),
    (
        "XII",
        "倒吊人",
        "The Hanged Man",
        ("臣服", "新视角", "牺牲", "耐心", "放手"),
        ("拖延", "殉道", "抗拒", "受害者心态", "卡住"),
        "换个角度看待局势，臣服与放手会带来全新的洞见。",
        "拖延与抗拒让你卡住，受害者心态只会延长痛苦。",
    ),
    (
        "XIII",
        "死神",
        "Death",
        ("转变", "结束", "过渡", "释放", "重生"),
        ("抗拒", "停滞", "恐惧改变", "执着", "衰退"),
        "一段重要的结束与转变正在发生，释放旧有才能重生。",
        "恐惧改变与执着过去，抗拒结束将导致停滞与衰退。",
    ),
    (
        "XIV",
        "节制",
        "Temperance",
        ("平衡", "节制", "耐心", "整合", "炼金"),
        ("失衡", "过度", "急躁", "错位", "极端"),
        "在两种力量间寻找平衡与整合，耐心炼金带来和谐。",
        "失衡、过度或急躁，错位与极端会破坏整合。",
    ),
    (
        "XV",
        "恶魔",
        "The Devil",
        ("束缚", "阴影", "上瘾", "物质主义", "诱惑"),
        ("解放", "挣脱", "抽离", "阴影工作", "回归自我"),
        "看清束缚与上瘾的模式，物质主义与诱惑需要被觉察。",
        "挣脱枷锁、面对阴影，这是回归自由的开始。",
    ),
    (
        "XVI",
        "高塔",
        "The Tower",
        ("剧变", "启示", "破坏", "突破", "危机"),
        ("回避", "恐惧", "抗拒", "延迟崩溃", "险逃"),
        "突如其来的剧变带来启示，旧结构破坏后才有真正突破。",
        "逃避或抗拒崩溃，延迟只会积累更大危机。",
    ),
    (
        "XVII",
        "星星",
        "The Star",
        ("希望", "灵感", "疗愈", "宁静", "更新"),
        ("绝望", "失联", "无望", "愤世嫉俗", "怀疑"),
        "希望、灵感与疗愈的能量涌现，宁静中你将重获更新。",
        "绝望、失联或愤世嫉俗，让你难以相信新的可能。",
    ),
    (
        "XVIII",
        "月亮",
        "The Moon",
        ("幻觉", "恐惧", "潜意识", "困惑", "梦境"),
        ("逐渐清晰", "面对恐惧", "克服幻觉", "释放", "真相"),
        "潜意识、恐惧与幻觉交织，梦境与困惑提示你面对阴影。",
        "真相逐渐清晰，克服恐惧与幻觉后，光明会显现。",
    ),
    (
        "XIX",
        "太阳",
        "The Sun",
        ("喜悦", "清晰", "活力", "成功", "真理"),
        ("悲伤", "延迟", "受阻的喜悦", "视野模糊", "削弱"),
        "喜悦、清晰与活力普照，成功与真理让你充满自信。",
        "喜悦被延迟或削弱，视野模糊带来悲伤与无力。",
    ),
    (
        "XX",
        "审判",
        "Judgement",
        ("重生", "召唤", "觉醒", "审判", "宽恕"),
        ("自我怀疑", "回避", "拒绝", "延迟觉醒", "恐惧"),
        "觉醒与召唤响起，重生、宽恕与审判带来更高层次的清算。",
        "自我怀疑与回避，延迟觉醒只因恐惧面对真相。",
    ),
    (
        "XXI",
        "世界",
        "The World",
        ("完成", "圆满", "实现", "整合", "庆祝"),
        ("未完成", "延迟", "未竟", "捷径", "未实现"),
        "一个完整循环走到圆满，实现与整合值得庆祝。",
        "未完成或延迟的结局，走捷径可能让成果无法实现。",
    ),
]

_MAJOR_CARDS: list[TarotCard] = [
    TarotCard(
        name_cn=name_cn,
        name_en=name_en,
        arcana="major",
        suit=None,
        number=number,
        upright_keywords=up_kw,
        reversed_keywords=rev_kw,
        upright_meaning=up_mean,
        reversed_meaning=rev_mean,
    )
    for number, name_cn, name_en, up_kw, rev_kw, up_mean, rev_mean in _MAJOR_RAW
]


# ---------------------------------------------------------------------------
# Minor Arcana (56 cards)
# ---------------------------------------------------------------------------
_SUIT_CONFIG: dict[str, dict[str, str]] = {
    "wands": {
        "name_cn": "权杖",
        "name_en": "Wands",
        "theme": "行动、事业与创造",
        "noun": "行动力",
        "energy": "热情与灵感",
    },
    "cups": {
        "name_cn": "圣杯",
        "name_en": "Cups",
        "theme": "情感、关系与内心",
        "noun": "情感",
        "energy": "爱与直觉",
    },
    "swords": {
        "name_cn": "宝剑",
        "name_en": "Swords",
        "theme": "思维、沟通与真相",
        "noun": "思想",
        "energy": "洞察与决断",
    },
    "pentacles": {
        "name_cn": "星币",
        "name_en": "Pentacles",
        "theme": "金钱、工作与身体",
        "noun": "物质",
        "energy": "稳定与成果",
    },
}

_NUMBER_ORDER: tuple[str, ...] = (
    "ace",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "page",
    "knight",
    "queen",
    "king",
)

_NUMBER_LABELS: dict[str, str] = {
    "ace": "首牌",
    "2": "二",
    "3": "三",
    "4": "四",
    "5": "五",
    "6": "六",
    "7": "七",
    "8": "八",
    "9": "九",
    "10": "十",
    "page": "侍从",
    "knight": "骑士",
    "queen": "王后",
    "king": "国王",
}

_NUMBER_DATA: dict[
    str,
    dict[str, tuple[str, ...] | str],
] = {
    "ace": {
        "up_kw": ("新开始", "机会", "潜能", "核心礼物"),
        "rev_kw": ("阻塞", "错过", "延迟", "潜能未开"),
        "up_mean": (
            "一张全新的{suit_noun}开端在{suit_theme}中展开，带着核心礼物"
            "与原始潜能，鼓励你信任直觉并大胆启程。"
        ),
        "rev_mean": (
            "新开端在{suit_theme}上受到阻塞，{suit_noun}的潜能尚未成熟，"
            "提示你别因犹豫或外部延迟而错失先机。"
        ),
    },
    "2": {
        "up_kw": ("平衡", "选择", "合作", "张力"),
        "rev_kw": ("失衡", "对立", "僵局", "勉强"),
        "up_mean": (
            "需要在{suit_theme}中做出选择或寻找平衡，两个方向各有张力，"
            "合作与耐心是突破僵局的关键。"
        ),
        "rev_mean": (
            "选择变得困难，{suit_theme}中的对立让你难以取舍，可能陷入僵持或勉强的平衡。"
        ),
    },
    "3": {
        "up_kw": ("初步成果", "表达", "庆祝", "扩张"),
        "rev_kw": ("过度", "冲突", "孤立", "挫败"),
        "up_mean": (
            "{suit_theme}开始出现初步成果，适合庆祝与分享，也提醒你在扩张中保持协作。"
        ),
        "rev_mean": (
            "成果被过度追求，{suit_theme}中可能出现小团体冲突或孤立感，需要回到初心。"
        ),
    },
    "4": {
        "up_kw": ("稳定", "巩固", "结构", "秩序"),
        "rev_kw": ("停滞", "固执", "封闭", "抗拒变化"),
        "up_mean": (
            "{suit_theme}进入稳定巩固期，适合打好基础、建立秩序，但也要避免固守不变。"
        ),
        "rev_mean": (
            "稳定变成停滞，{suit_theme}中可能存在固执或封闭，提醒你不要抗拒必要的改变。"
        ),
    },
    "5": {
        "up_kw": ("冲突", "损失", "挑战", "不稳定"),
        "rev_kw": ("恢复", "缓和", "吸取教训", "走出困境"),
        "up_mean": (
            "{suit_theme}面临冲突或损失，这是挑战最激烈的时刻，"
            "但也蕴藏着改变与成长的可能。"
        ),
        "rev_mean": (
            "冲突逐渐缓和，{suit_theme}开始走出低谷，提示你从损失中学习并允许自己恢复。"
        ),
    },
    "6": {
        "up_kw": ("和谐", "恢复", "过渡", "给予"),
        "rev_kw": ("自私", "沉溺过去", "失衡", "拖延"),
        "up_mean": (
            "{suit_theme}出现调和与过渡的能量，适合修复关系、分享成果，并顺应变化向前。"
        ),
        "rev_mean": (
            "过去的问题仍被紧抓不放，{suit_theme}中存在失衡或自私，提醒你放下执念。"
        ),
    },
    "7": {
        "up_kw": ("反思", "评估", "选择", "坚持"),
        "rev_kw": ("逃避", "精疲力竭", "错误方向", "误判"),
        "up_mean": (
            "需要在{suit_theme}中停下来评估方向，凭借坚持与勇气做出选择，避免盲目推进。"
        ),
        "rev_mean": (
            "评估变成逃避或焦虑，{suit_theme}的努力方向可能有误，"
            "提醒你先休息再重新判断。"
        ),
    },
    "8": {
        "up_kw": ("行动", "速度", "熟练", "推进"),
        "rev_kw": ("延迟", "受阻", "瓶颈", "焦躁"),
        "up_mean": ("{suit_theme}进入快速推进期，行动果断、节奏流畅，适合乘胜追击。"),
        "rev_mean": (
            "速度与方向失控，{suit_theme}可能遭遇延迟或瓶颈，提醒你别因焦躁而自乱阵脚。"
        ),
    },
    "9": {
        "up_kw": ("完成", "满足", "丰盛", "接近目标"),
        "rev_kw": ("贪婪", "焦虑", "过度依赖", "未准备好"),
        "up_mean": (
            "{suit_theme}接近完成，收获丰盛但也伴随压力，提醒你珍惜成果并保持谦逊。"
        ),
        "rev_mean": (
            "丰盛变成负担，{suit_theme}中可能存在贪婪或焦虑，提示你检视自己的真实需求。"
        ),
    },
    "10": {
        "up_kw": ("完成", "顶点", "结果", "圆满"),
        "rev_kw": ("结束", "崩溃", "不堪重负", "释放旧模式"),
        "up_mean": (
            "{suit_theme}到达一个阶段的顶点，既是圆满结果，"
            "也提示你承担过多的部分需要收尾。"
        ),
        "rev_mean": (
            "旧模式达到临界点，{suit_theme}需要结束或释放，虽然沉重，却是重生的前奏。"
        ),
    },
    "page": {
        "up_kw": ("探索", "学习", "消息", "萌芽"),
        "rev_kw": ("肤浅", "拖延", "缺乏经验", "误传"),
        "up_mean": (
            "一位充满好奇的探索者出现在{suit_theme}中，带来新消息与学习机会，"
            "鼓励你以初学者心态去体验。"
        ),
        "rev_mean": (
            "消息被误读或学习流于表面，{suit_theme}中的新机会因缺乏经验而延误。"
        ),
    },
    "knight": {
        "up_kw": ("行动", "追求", "冲劲", "冒险"),
        "rev_kw": ("冲动", "鲁莽", "急躁", "虎头蛇尾"),
        "up_mean": (
            "一股强烈的{suit_noun}驱使你追求目标，行动迅速、冲劲十足，适合迎接挑战。"
        ),
        "rev_mean": (
            "冲劲变成鲁莽，{suit_theme}中的急躁可能导致冲突或半途而废，需要先稳住方向。"
        ),
    },
    "queen": {
        "up_kw": ("成熟", "直觉", "照顾", "包容"),
        "rev_kw": ("过度保护", "情绪化", "依赖", "操控"),
        "up_mean": (
            "以成熟与包容的姿态掌控{suit_theme}，善用直觉滋养自己与他人，"
            "情感深沉而稳定。"
        ),
        "rev_mean": (
            "成熟变成过度保护或情绪操控，{suit_theme}中可能出现"
            "依赖与冷漠交替，需要设立边界。"
        ),
    },
    "king": {
        "up_kw": ("稳定", "领导力", "掌控", "决策"),
        "rev_kw": ("专制", "固执", "僵化", "控制欲"),
        "up_mean": (
            "在{suit_theme}中展现成熟的领导力与决策力，能够稳定掌控局面，"
            "是值得依靠的权威形象。"
        ),
        "rev_mean": (
            "权威变成专制，{suit_theme}中可能因固执或控制欲而僵化，"
            "提醒你别让掌控变成压迫。"
        ),
    },
}

_SUIT_THEME_WORDS: dict[str, tuple[str, ...]] = {
    "wands": (
        "热情",
        "灵感",
        "目标",
        "创造",
        "冒险",
        "事业",
        "动力",
        "计划",
        "竞争",
        "胜利",
        "探索",
        "冲劲",
        "领导力",
        "丰收",
    ),
    "cups": (
        "爱情",
        "情感",
        "直觉",
        "友谊",
        "潜意识",
        "关系",
        "温柔",
        "共情",
        "和谐",
        "疗愈",
        "幻想",
        "浪漫",
        "包容",
        "满足",
    ),
    "swords": (
        "思想",
        "真相",
        "沟通",
        "挑战",
        "决策",
        "清晰",
        "言辞",
        "冲突",
        "分析",
        "边界",
        "理智",
        "焦虑",
        "洞察",
        "判断",
    ),
    "pentacles": (
        "金钱",
        "健康",
        "稳定",
        "成果",
        "实际",
        "财富",
        "身体",
        "工作",
        "耐心",
        "收获",
        "资源",
        "安全",
        "经营",
        "丰盛",
    ),
}

# Shadow-side suit theme words, aligned with _NUMBER_ORDER (ace..king).
# Used only for reversed keywords so blocked/excess meanings stay coherent.
_SUIT_THEME_WORDS_REVERSED: dict[str, tuple[str, ...]] = {
    "wands": (
        "倦怠",
        "迷失",
        "受阻",
        "动荡",
        "余波",
        "失落",
        "迷茫",
        "延迟",
        "焦虑",
        "崩溃",
        "浮躁",
        "鲁莽",
        "急躁",
        "专断",
    ),
    "cups": (
        "压抑",
        "失和",
        "孤立",
        "封闭",
        "释然",
        "沉溺",
        "幻灭",
        "徘徊",
        "贪求",
        "破裂",
        "敏感",
        "空想",
        "情绪化",
        "冷漠",
    ),
    "swords": (
        "混乱",
        "僵持",
        "刺痛",
        "焦躁",
        "和解",
        "滞留",
        "败露",
        "挣脱",
        "梦魇",
        "重生",
        "多疑",
        "偏激",
        "苛责",
        "暴虐",
    ),
    "pentacles": (
        "错失",
        "失衡",
        "敷衍",
        "固守",
        "回暖",
        "依附",
        "浮躁",
        "怠惰",
        "空虚",
        "流失",
        "散漫",
        "停滞",
        "操劳",
        "贪婪",
    ),
}

# English number words used to build standard minor arcana names.
_NUMBER_EN: dict[str, str] = {
    "ace": "Ace",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine",
    "10": "Ten",
    "page": "Page",
    "knight": "Knight",
    "queen": "Queen",
    "king": "King",
}


def _build_keywords(
    base: tuple[str, ...], suit: str, index: int, *, reversed_: bool = False
) -> tuple[str, ...]:
    """Add one suit-specific keyword to the base keyword tuple."""
    words = _SUIT_THEME_WORDS_REVERSED if reversed_ else _SUIT_THEME_WORDS
    extra = words[suit][index]
    if extra in base:
        return base
    return base + (extra,)


def _build_minor_cards() -> list[TarotCard]:
    """Build the 56 minor arcana cards from suit themes and number patterns."""
    cards: list[TarotCard] = []
    for suit_key, cfg in _SUIT_CONFIG.items():
        for idx, number_key in enumerate(_NUMBER_ORDER):
            data = _NUMBER_DATA[number_key]
            label = _NUMBER_LABELS[number_key]
            name_cn = f"{cfg['name_cn']}{label}"
            name_en = f"{_NUMBER_EN[number_key]} of {cfg['name_en']}"
            up_kw = _build_keywords(data["up_kw"], suit_key, idx)
            rev_kw = _build_keywords(data["rev_kw"], suit_key, idx, reversed_=True)
            up_mean = str(data["up_mean"]).format(
                suit_theme=cfg["theme"], suit_noun=cfg["noun"]
            )
            rev_mean = str(data["rev_mean"]).format(
                suit_theme=cfg["theme"], suit_noun=cfg["noun"]
            )
            cards.append(
                TarotCard(
                    name_cn=name_cn,
                    name_en=name_en,
                    arcana="minor",
                    suit=suit_key,
                    number=number_key,
                    upright_keywords=up_kw,
                    reversed_keywords=rev_kw,
                    upright_meaning=up_mean,
                    reversed_meaning=rev_mean,
                )
            )
    return cards


DECK: list[TarotCard] = _MAJOR_CARDS + _build_minor_cards()
