from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict


@dataclass
class Tool:
    name: str
    desc: str
    fn: Callable[[dict], dict]


class Agent:
    async def run(self, tools: Dict[str, Tool], task: str) -> dict:
        steps = []
        if "extract" in task.lower():
            steps.append({"extract": tools["extract"].fn({"text": task})})
        if (
            "question" in task.lower()
            or "answer" in task.lower()
            or "qa" in task.lower()
        ):
            steps.append({"qa": tools["qa"].fn({"question": task, "context": task})})
        return {"task": task, "steps": steps}
