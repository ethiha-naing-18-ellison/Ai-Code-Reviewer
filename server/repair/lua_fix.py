import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class LuaRepair(RepairEngineBase):
    language = "lua"
    extensions = (".lua",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix print statements (comment them out)
        if re.search(r'\bprint\s*\(', text):
            text = re.sub(r'\bprint\s*\(', r'-- AUTOFIX: print(', text)
            applied.append("LUA.AUTOFIX.PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(local\s+)?(\w+)\s*=', line):
                var_match = re.match(r'\s*(local\s+)?(\w+)\s*=', line)
                if var_match:
                    var_name = var_match.group(2)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"-- AUTOFIX: unused variable -> {line}"
                        applied.append("LUA.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'-- TODO: AUTOFIX magic number \1', text)
            applied.append("LUA.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix global variables
        if re.search(r'\b(\w+)\s*=', text):
            # Check for global variable assignments (not local)
            lines = text.split('\n')
            new_lines = []
            for line in lines:
                if re.match(r'\s*(\w+)\s*=', line) and not re.match(r'\s*local\s+', line):
                    var_match = re.match(r'\s*(\w+)\s*=', line)
                    if var_match:
                        var_name = var_match.group(1)
                        if not var_name.startswith('_'):
                            line = f"-- TODO: AUTOFIX consider local -> {line}"
                            applied.append("LUA.AUTOFIX.GLOBAL_VAR_NOTE")
                new_lines.append(line)
            text = '\n'.join(new_lines)
        
        # 5. Fix missing local declarations
        if re.search(r'\bfor\s+(\w+)\s*=', text):
            text = re.sub(r'\bfor\s+(\w+)\s*=', r'for local \1 =', text)
            applied.append("LUA.AUTOFIX.FOR_LOOP_LOCAL")
        
        # 6. Fix table access without quotes
        if re.search(r'\[(\w+)\]', text):
            text = re.sub(r'\[(\w+)\]', r'["\1"]', text)
            applied.append("LUA.AUTOFIX.TABLE_ACCESS_QUOTES")
        
        # 7. Fix string concatenation
        if re.search(r'\.\.', text):
            text = re.sub(r'\.\.', r'.. -- TODO: AUTOFIX consider string.format', text)
            applied.append("LUA.AUTOFIX.STRING_CONCAT_NOTE")
        
        # 8. Fix nil comparisons
        if re.search(r'\b(\w+)\s*==\s*nil\b', text):
            text = re.sub(r'\b(\w+)\s*==\s*nil\b', r'\1 == nil -- TODO: AUTOFIX consider not \1', text)
            applied.append("LUA.AUTOFIX.NIL_COMPARISON_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = LuaRepair()
