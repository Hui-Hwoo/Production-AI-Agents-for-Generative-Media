"""The agent helpers from lesson 2.2, for the notebooks of 2.3 and 2.4.

lesson_model is the model from 2.2 with two fallbacks. token_factory_model is one model with no
fallback: 2.4 compares judge models with it. NamedCallback prints every tool call an agent makes.
show_gallery shows images in the notebook.
"""

import base64
import html
import os
from pathlib import Path

from pydantic_ai.messages import FunctionToolCallEvent

MODEL_NAME = "zai-org/GLM-5.3-Flash"  # the model from 2.2
FALLBACK_NAMES = ("MiniMaxAI/MiniMax-M3.1-Flash", "nvidia/Nemotron-3.5-Super-VL")
BASE_URL = "https://api.tokenfactory.nebius.com/v1/"
API_KEY_VAR = "NEBIUS_API_KEY"

# Change from the course code: without a Token Factory key, the same judge model
# (GLM-5.3-Flash) runs on OpenRouter. Set OPENROUTER_API_KEY in .env to switch;
# OPENROUTER_MODEL overrides the model id. The fallbacks are left out there.
if os.environ.get("OPENROUTER_API_KEY") and not os.environ.get("NEBIUS_API_KEY"):
    MODEL_NAME = os.environ.get("OPENROUTER_MODEL", "z-ai/glm-5.3-flash:free")
    FALLBACK_NAMES = ()
    BASE_URL = "https://openrouter.ai/api/v1"
    API_KEY_VAR = "OPENROUTER_API_KEY"


def token_factory_model(model_name: str):
    """One model on Nebius Token Factory (or OpenRouter, see above), with no fallback."""
    from pydantic_ai.models.openai import OpenAIChatModel
    from pydantic_ai.providers.openai import OpenAIProvider

    return OpenAIChatModel(
        model_name=model_name,
        provider=OpenAIProvider(base_url=BASE_URL, api_key=os.environ[API_KEY_VAR]),
    )


def lesson_model():
    """The model from 2.2 on Nebius Token Factory, with two fallbacks.

    An agent run makes many LLM calls, and a busy model sometimes answers "System is
    overloaded" (HTTP 529). FallbackModel sends the same request to the next model then, so one
    busy model doesn't break the run. All three read images. A call a fallback answered costs
    that model's price.
    """
    from pydantic_ai.models.fallback import FallbackModel

    return FallbackModel(*(token_factory_model(name) for name in (MODEL_NAME, *FALLBACK_NAMES)))


def show_gallery(items: list[tuple[str | Path, str]], width: int = 240):
    """Show images side by side, each with a caption under it: [(path, caption), ...]."""
    from IPython.display import HTML

    cells = []
    for path, caption in items:
        path = Path(path)
        mime = "image/webp" if path.suffix == ".webp" else "image/png"
        data = base64.b64encode(path.read_bytes()).decode()
        cells.append(
            f'<figure style="margin:4px;width:{width}px">'
            f'<img src="data:{mime};base64,{data}" style="width:100%">'
            f'<figcaption style="font-size:12px;white-space:pre-line">{html.escape(caption)}</figcaption></figure>'
        )
    return HTML(f'<div style="display:flex;flex-wrap:wrap">{"".join(cells)}</div>')


class NamedCallback:
    def __init__(self, agent):
        self.agent_name = agent.name

    async def print_function_calls(self, ctx, event):
        if hasattr(event, "__aiter__"):
            async for sub in event:
                await self.print_function_calls(ctx, sub)
            return

        if isinstance(event, FunctionToolCallEvent):
            tool_name = event.part.tool_name
            args = event.part.args
            print(f"TOOL CALL ({self.agent_name}): {tool_name}({args})")

    async def __call__(self, ctx, event):
        return await self.print_function_calls(ctx, event)
