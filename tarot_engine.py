"""Tarot drawing engine and spread definitions."""

from __future__ import annotations

import random
from dataclasses import dataclass

from .tarot_data import DECK, TarotCard


@dataclass
class DrawnCard:
    """A tarot card drawn for a specific spread position."""

    card: TarotCard
    is_reversed: bool
    position: str


@dataclass(frozen=True)
class Spread:
    """A tarot spread with named positions."""

    key: str
    name_cn: str
    positions: tuple[str, ...]
    description: str


SPREADS: dict[str, Spread] = {
    "single": Spread(
        key="single",
        name_cn="单张指引",
        positions=("指引",),
        description="每日一抽，快速获取当下最需要的核心提醒。",
    ),
    "three": Spread(
        key="three",
        name_cn="三张牌阵",
        positions=("过去", "现在", "未来"),
        description="按时间线拆解问题，看清过去根源、现在状态与未来趋势。",
    ),
    "celtic": Spread(
        key="celtic",
        name_cn="凯尔特十字",
        positions=(
            "现况",
            "阻碍",
            "根基",
            "过去",
            "目标",
            "近未来",
            "自我",
            "环境",
            "希望与恐惧",
            "结果",
        ),
        description="经典十张牌阵，适合复杂问题与重大决策。",
    ),
}

SPREAD_ALIASES: dict[str, str] = {
    # single-card aliases
    "单张": "single",
    "single": "single",
    "1": "single",
    "每日": "single",
    "daily": "single",
    # three-card aliases
    "三张": "three",
    "three": "three",
    "3": "three",
    "三牌": "three",
    # celtic cross aliases
    "凯尔特": "celtic",
    "celtic": "celtic",
    "十字": "celtic",
    "凯尔特十字": "celtic",
    "celtic_cross": "celtic",
}


class TarotEngine:
    """Draw tarot cards for configured spreads."""

    def __init__(
        self,
        *,
        enable_reversed: bool = True,
        reversed_probability: float = 0.5,
    ) -> None:
        """Initialize the tarot engine.

        Args:
            enable_reversed: Whether reversed cards are possible.
            reversed_probability: Probability of a reversed card, clamped to [0, 1].
        """
        self.enable_reversed = enable_reversed
        self.reversed_probability = max(0.0, min(1.0, reversed_probability))

    def draw(self, spread_key: str) -> list[DrawnCard]:
        """Draw the requested spread without repeating cards.

        Args:
            spread_key: A key present in ``SPREADS``.

        Returns:
            A list of ``DrawnCard`` matching the spread positions.

        Raises:
            ValueError: If the spread key is unknown.
        """
        spread = SPREADS.get(spread_key)
        if spread is None:
            raise ValueError(f"Unknown spread: {spread_key}")

        drawn = random.sample(DECK, len(spread.positions))
        result: list[DrawnCard] = []
        for card, position in zip(drawn, spread.positions, strict=True):
            is_reversed = False
            if self.enable_reversed:
                is_reversed = random.random() < self.reversed_probability
            result.append(
                DrawnCard(card=card, is_reversed=is_reversed, position=position)
            )
        return result

    @staticmethod
    def resolve_spread(token: str) -> str | None:
        """Resolve a user token to a canonical spread key.

        Args:
            token: Raw user input (case-insensitive).

        Returns:
            Canonical spread key or ``None`` if not recognized.
        """
        normalized = token.strip().lower()
        if normalized in SPREADS:
            return normalized
        return SPREAD_ALIASES.get(normalized)
