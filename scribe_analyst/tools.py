from __future__ import annotations

from markdown_it import MarkdownIt
from pydantic_settings import BaseSettings

from .core import Tool


class Settings(BaseSettings):
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"


S = Settings(_env_file=".env", _env_file_encoding="utf-8")


def extract(args):
    md = MarkdownIt()
    tokens = md.parse(args.get("text", ""))
    headings = [
        t.content for t in tokens if t.type == "heading_open" or t.type == "inline"
    ]
    return {"headings": [h for h in headings if h]}


def qa(args):
    q, ctx = args.get("question", ""), args.get("context", "")
    if S.openai_api_key:
        import httpx

        headers = {"Authorization": f"Bearer {S.openai_api_key}"}
        payload = {
            "model": S.openai_model,
            "messages": [
                {"role": "system", "content": "Answer strictly from context."},
                {"role": "user", "content": f"Q: {q}\nContext:\n{ctx}"},
            ],
        }
        r = httpx.post(
            "https://api.openai.com/v1/chat/completions",
            json=payload,
            headers=headers,
            timeout=30,
        )
        r.raise_for_status()
        return {"answer": r.json()["choices"][0]["message"]["content"]}
    return {"answer": ctx[:300]}


TOOLS = {
    "extract": Tool("extract", "Extract markdown headings", extract),
    "qa": Tool("qa", "OpenAI QA over context", qa),
}
