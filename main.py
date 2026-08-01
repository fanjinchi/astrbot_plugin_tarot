"""AstrBot tarot divination plugin main module."""

from __future__ import annotations

from astrbot.api import AstrBotConfig, logger
from astrbot.api.event import AstrMessageEvent, filter
from astrbot.api.star import Context, Star
from astrbot.core.star.filter.command import GreedyStr

from .formatter import format_for_llm, format_help, format_reading
from .tarot_engine import SPREADS, TarotEngine


class TarotPlugin(Star):
    """Tarot divination plugin for AstrBot."""

    def __init__(self, context: Context, config: AstrBotConfig) -> None:
        """Initialize the tarot plugin.

        Args:
            context: AstrBot context.
            config: Plugin configuration.
        """
        super().__init__(context)
        self.config = config

        enable_reversed = bool(config.get("enable_reversed", True))
        reversed_probability = float(config.get("reversed_probability", 0.5))

        self.engine = TarotEngine(
            enable_reversed=enable_reversed,
            reversed_probability=reversed_probability,
        )
        logger.info("塔罗占卜插件初始化成功")

    @filter.command("tarot")
    async def tarot(self, event: AstrMessageEvent, args: GreedyStr):
        """塔罗牌抽牌占卜，支持 /tarot、/tarot 三张 [问题]、/tarot 凯尔特 [问题]"""
        try:
            raw = str(args).strip()
            tokens = raw.split(None, 1)

            spread_key = "single"
            question = ""

            if tokens:
                first_token = tokens[0]
                resolved = self.engine.resolve_spread(first_token)
                if resolved is not None:
                    spread_key = resolved
                    question = tokens[1].strip() if len(tokens) > 1 else ""
                elif first_token.lower() in {"帮助", "help", "?"}:
                    yield event.plain_result(format_help())
                    return
                else:
                    question = raw

            drawn = self.engine.draw(spread_key)
            text = format_reading(SPREADS[spread_key], drawn, question=question)
            yield event.plain_result(text)

        except Exception:
            logger.exception("塔罗占卜插件处理命令时出错")
            yield event.plain_result("🔮 抽牌时出现了问题，请稍后再试～")

    @filter.llm_tool(name="tarot_reading")
    async def tarot_reading_tool(
        self,
        event: AstrMessageEvent,
        spread: str = "single",
        question: str = "",
    ) -> str:
        """当用户要求进行塔罗占卜、抽塔罗牌或查看运势时（例如"帮我占卜一下""抽张塔罗牌""看看我今天的运势""算算我的感情/事业/学业"），调用本工具抽取牌面。调用后请根据返回的牌名、牌位、正逆位与关键词，为用户撰写详细、贴心的个性化解读，不要直接复述牌面数据。与塔罗占卜无关的普通对话不要调用本工具。

        Args:
            spread(string): 牌阵类型：single=单张指引（每日运势/简单问题），three=三张牌阵（过去/现在/未来，一般问题），celtic=凯尔特十字（复杂问题/重大决策）。默认 single
            question(string): 用户想占卜的问题，尽量保留用户原话；用户未提具体问题时传空字符串
        """
        try:
            resolved = self.engine.resolve_spread(spread) or "single"
            drawn = self.engine.draw(resolved)
            return format_for_llm(SPREADS[resolved], drawn, question=question)
        except Exception:
            logger.exception("塔罗占卜插件 LLM 工具调用失败")
            return "塔罗抽牌工具暂时不可用，请稍后再试。"

    async def terminate(self) -> None:
        """Called when the plugin is unloaded."""
        logger.info("塔罗占卜插件已卸载")
