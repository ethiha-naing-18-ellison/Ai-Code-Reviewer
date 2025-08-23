from typing import Dict, List, Tuple, Optional
try:
    from ..models import Issue
except ImportError:
    from models import Issue

class RepairResult:
    def __init__(self, patched_text: str, applied_fixes: List[str]):
        self.patched_text = patched_text
        self.applied_fixes = applied_fixes

class RepairEngineBase:
    language: str = "generic"
    extensions: Tuple[str, ...] = tuple()

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        """Return patched_text and list of applied fix ruleIds."""
        raise NotImplementedError()
