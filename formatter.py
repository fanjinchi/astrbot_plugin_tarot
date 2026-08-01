"""Format tarot readings for users and LLM tool responses."""

from __future__ import annotations

from .tarot_engine import DrawnCard, Spread


def _orientation_label(is_reversed: bool) -> str:
    """Return a human-readable orientation label."""
    return "逆位 ⬇️" if is_reversed else "正位 ⬆️"


def _keywords(drawn: DrawnCard) -> str:
    """Return the keyword list for the drawn orientation."""
    if drawn.is_reversed:
        return "、".join(drawn.card.reversed_keywords)
    return "、".join(drawn.card.upright_keywords)


def _meaning(drawn: DrawnCard) -> str:
    """Return the meaning text for the drawn orientation."""
    if drawn.is_reversed:
        return drawn.card.reversed_meaning
    return drawn.card.upright_meaning


def format_reading(
    spread: Spread,
    drawn_cards: list[DrawnCard],
    question: str = "",
) -> str:
    """Format a user-facing tarot reading.

    Args:
        spread: The spread used for the reading.
        drawn_cards: Cards drawn for each spread position.
        question: Optional user question.

    Returns:
        A formatted string suitable for direct reply.
    """
    lines: list[str] = [f"🔮 塔罗占卜 · {spread.name_cn}"]
    if question:
        lines.append(f"📝 问题：{question}")

    lines.append("")  # blank line before cards

    for drawn in drawn_cards:
        lines.append(
            f"【{drawn.position}】{drawn.card.name_cn} {drawn.card.name_en} · "
            f"{_orientation_label(drawn.is_reversed)}"
        )
        lines.append(f"▸ 关键词：{_keywords(drawn)}")
        lines.append(f"▸ 牌义：{_meaning(drawn)}")
        lines.append("")  # blank line between cards

    lines.append("💡 以上牌面可供参考，不妨带着问题与 AI 深入聊聊～")
    lines.append("────────────────")
    lines.append("🃏 塔罗结果仅供娱乐与自我探索，不构成任何专业建议")

    return "\n".join(lines)


def format_for_llm(
    spread: Spread,
    drawn_cards: list[DrawnCard],
    question: str = "",
) -> str:
    """Format a compact, structured reading for LLM interpretation.

    Args:
        spread: The spread used for the reading.
        drawn_cards: Cards drawn for each spread position.
        question: Optional user question.

    Returns:
        A structured string meant to be consumed by an LLM.
    """
    lines: list[str] = [
        f"牌阵：{spread.name_cn}",
        f"牌位顺序：{' / '.join(spread.positions)}",
    ]
    if question:
        lines.append(f"问题：{question}")

    lines.append("")
    lines.append("抽牌结果：")

    for idx, drawn in enumerate(drawn_cards, start=1):
        orientation = "逆位" if drawn.is_reversed else "正位"
        lines.append(
            f"{idx}. 【{drawn.position}】{drawn.card.name_cn} "
            f"{drawn.card.name_en} · {orientation}"
        )
        lines.append(f"   关键词：{_keywords(drawn)}")
        lines.append(f"   简义：{_meaning(drawn)}")

    lines.append("")
    lines.append(
        "以上为抽牌结果，请结合位置含义与正逆位为用户做详细解读，结果仅供参考娱乐。"
    )

    return "\n".join(lines)


def format_help() -> str:
    """Return the plugin help text."""
    return (
        "🔮 塔罗占卜使用说明\n"
        "\n"
        "命令：\n"
        "  /tarot              单张指引\n"
        "  /tarot 三张 [问题]   过去/现在/未来 三牌阵\n"
        "  /tarot 凯尔特 [问题] 凯尔特十字十张牌阵\n"
        "\n"
        "牌阵说明：\n"
        "  · 单张指引：每日一抽，聚焦当下核心信息。\n"
        "  · 三张牌阵：看清问题根源、现状与可能趋势。\n"
        "  · 凯尔特十字：10 张牌，适合复杂问题与重大决策。\n"
        "\n"
        "💡 抽牌后可直接与 AI 继续对话，让它为你深入解读牌面。"
    )
