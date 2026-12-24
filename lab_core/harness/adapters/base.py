from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Action:
    tool: str
    args: dict
    call_id: str | None = None
    native_part: dict | None = None


class ModelAdapter(ABC):
    @abstractmethod
    def turn(self, prompt: str, history: list[dict]) -> Action:
        """Return one tool call from the assignment and prior messages."""


class OfflineOracleAdapter(ModelAdapter):
    """An explicitly privileged replay fixture. Never use for a model result."""
    def __init__(self, folder, filename):
        self.actions = iter([
            Action("glob", {"pattern": "documents/*"}),
            Action("write", {"path": "output/"+filename, "content": (folder/filename).read_bytes()}),
            Action("write", {"path": "output/verdict.json", "content": (folder/"verdict.json").read_text()}),
            Action("finish", {})
        ])

    def turn(self, prompt, history):
        return next(self.actions)
