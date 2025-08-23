import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

_RULES = [
    # Insecure HTTP -> HTTPS (comment if domain may not support https)
    ("GEN.AUTOFIX.HTTP_TO_HTTPS", r"\"http://", "\"https://", "info"),
    # Hardcoded secret -> redaction comment
    ("GEN.AUTOFIX.REDACT_SECRET", r"((api[_-]?key|secret|password)\s*[:=]\s*[\"'][^\"']+[\"'])", r"# AUTOFIX redacted: \1", "security"),
    # SQL concat hint: comment lines that look like raw concat
    ("GEN.AUTOFIX.SQL_CONCAT_COMMENT", r"(SELECT|UPDATE|DELETE|INSERT)[^\n]*\+[^;\n]*", r"/* AUTOFIX review: parameterize */ \\g<0>", "warning"),
    # Broad catch in C-like (catch (...) or catch(Exception))
    ("GEN.AUTOFIX.BROAD_CATCH_NOTE", r"catch\s*\(\s*(\.\.\.|Exception)\s*\)\s*\{", r"catch (\1) { /* TODO: AUTOFIX narrow exception type */", "warning"),
]

class GenericPatternRepair(RepairEngineBase):
    language = "generic"
    extensions = (".js",".jsx",".ts",".tsx",".java",".cs",".c",".cpp",".h",".hpp",".go",".rs",".php",".phtml",
                  ".rb",".erb",".swift",".kt",".kts",".scala",".m",".mm",".dart",".lua",".pl",".pm",".r",".R",
                  ".sh",".bash",".ps1",".psm1",".sql",".mli",".ml",".fs",".fsi",".fsx",".erl",".hrl",".clj",".cljs",".cljc",
                  ".f",".for",".f90",".f95",".cob",".cbl",".pas",".dpr",".adb",".ads",".sol",".vhd",".vhdl",".sv",".svh",".v",
                  ".tcl",".hx",".elm",".cu",".cuh",".cl",".asm",".s")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        for rule_id, pat, repl, sev in _RULES:
            new_text, n = re.subn(pat, repl, text, flags=re.IGNORECASE)
            if n > 0:
                text = new_text
                applied.append(rule_id)
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = GenericPatternRepair()
