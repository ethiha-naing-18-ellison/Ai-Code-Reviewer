import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class ElixirRepair(RepairEngineBase):
    language = "elixir"
    extensions = (".ex", ".exs")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix IO.puts/IO.inspect statements (comment them out)
        if re.search(r'\b(IO\.puts|IO\.inspect)\s*\(', text):
            text = re.sub(r'\b(IO\.puts|IO\.inspect)\s*\(', r'# AUTOFIX: \1(', text)
            applied.append("ELIXIR.AUTOFIX.IO_PUTS_INSPECT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s*=', line):
                var_match = re.match(r'\s*(\w+)\s*=', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("ELIXIR.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("ELIXIR.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing pattern matching
        if re.search(r'\bcase\s+\w+\s+do', text):
            text = re.sub(r'\bcase\s+(\w+)\s+do', r'# TODO: AUTOFIX add pattern matching -> case \1 do', text)
            applied.append("ELIXIR.AUTOFIX.PATTERN_MATCHING_NOTE")
        
        # 5. Fix missing error handling
        if re.search(r'\b(File\.read|File\.write)\s*\(', text):
            text = re.sub(r'\b(File\.read|File\.write)\s*\(', r'# TODO: AUTOFIX add error handling -> \1(', text)
            applied.append("ELIXIR.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix missing guard clauses
        if re.search(r'def\s+\w+\s*\([^)]*\)\s*do', text):
            text = re.sub(r'(def\s+\w+\s*\([^)]*\))\s*do', r'\1 when is_binary(x) do # TODO: AUTOFIX add guard clause', text)
            applied.append("ELIXIR.AUTOFIX.GUARD_CLAUSE_NOTE")
        
        # 7. Fix missing documentation
        if re.search(r'^def\s+', text, re.MULTILINE):
            text = re.sub(r'^(def\s+)', r'# TODO: AUTOFIX add @doc\n\1', text, flags=re.MULTILINE)
            applied.append("ELIXIR.AUTOFIX.DOCUMENTATION_NOTE")
        
        # 8. Fix missing @spec annotations
        if re.search(r'^def\s+\w+', text, re.MULTILINE):
            text = re.sub(r'^(def\s+\w+)', r'# TODO: AUTOFIX add @spec\n\1', text, flags=re.MULTILINE)
            applied.append("ELIXIR.AUTOFIX.SPEC_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = ElixirRepair()
