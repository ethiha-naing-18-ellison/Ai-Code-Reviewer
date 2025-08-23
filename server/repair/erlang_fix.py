import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class ErlangRepair(RepairEngineBase):
    language = "erlang"
    extensions = (".erl", ".hrl")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix io:format/io:write statements (comment them out)
        if re.search(r'\b(io:format|io:write)\s*\(', text):
            text = re.sub(r'\b(io:format|io:write)\s*\(', r'% AUTOFIX: \1(', text)
            applied.append("ERLANG.AUTOFIX.IO_FORMAT_WRITE_COMMENTED")
        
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
                        line = f"% AUTOFIX: unused variable -> {line}"
                        applied.append("ERLANG.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'% TODO: AUTOFIX magic number \1', text)
            applied.append("ERLANG.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing function documentation
        if re.search(r'^\w+\s*\([^)]*\)\s*->', text, re.MULTILINE):
            text = re.sub(r'^(\w+\s*\([^)]*\)\s*->)', r'%% TODO: AUTOFIX add function documentation\n\1', text, flags=re.MULTILINE)
            applied.append("ERLANG.AUTOFIX.FUNCTION_DOC_NOTE")
        
        # 5. Fix missing error handling
        if re.search(r'\b(file:read_file|file:write_file)\s*\(', text):
            text = re.sub(r'\b(file:read_file|file:write_file)\s*\(', r'% TODO: AUTOFIX add error handling -> \1(', text)
            applied.append("ERLANG.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix missing module declaration
        if not re.search(r'-module\s*\(', text):
            text = '-module(my_module).\n' + text
            applied.append("ERLANG.AUTOFIX.ADDED_MODULE")
        
        # 7. Fix missing export declaration
        if re.search(r'^\w+\s*\([^)]*\)\s*->', text, re.MULTILINE) and not re.search(r'-export\s*\(', text):
            text = '-export([my_function/1]).\n' + text
            applied.append("ERLANG.AUTOFIX.ADDED_EXPORT")
        
        # 8. Fix missing pattern matching
        if re.search(r'case\s+\w+\s+of', text):
            text = re.sub(r'case\s+(\w+)\s+of', r'% TODO: AUTOFIX add pattern matching -> case \1 of', text)
            applied.append("ERLANG.AUTOFIX.PATTERN_MATCHING_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = ErlangRepair()
