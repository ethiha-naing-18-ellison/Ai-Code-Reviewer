import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class VbNetRepair(RepairEngineBase):
    language = "vbnet"
    extensions = (".vb",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix Console.WriteLine statements (comment them out)
        if re.search(r'\bConsole\.WriteLine\s*\(', text):
            text = re.sub(r'\bConsole\.WriteLine\s*\(', r"' AUTOFIX: Console.WriteLine(", text)
            applied.append("VBNET.AUTOFIX.CONSOLE_WRITELINE_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(Dim|Dim\s+\w+)\s+(\w+)', line):
                var_match = re.match(r'\s*(Dim|Dim\s+\w+)\s+(\w+)', line)
                if var_match:
                    var_name = var_match.group(2)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"' AUTOFIX: unused variable -> {line}"
                        applied.append("VBNET.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r"' TODO: AUTOFIX magic number \1", text)
            applied.append("VBNET.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix On Error Resume Next
        if re.search(r'\bOn\s+Error\s+Resume\s+Next\b', text):
            text = re.sub(r'\bOn\s+Error\s+Resume\s+Next\b', r"' TODO: AUTOFIX avoid On Error Resume Next", text)
            applied.append("VBNET.AUTOFIX.ON_ERROR_RESUME_NEXT_NOTE")
        
        # 5. Fix missing Option statements
        if not re.search(r'Option\s+Explicit', text):
            text = 'Option Explicit\n' + text
            applied.append("VBNET.AUTOFIX.ADDED_OPTION_EXPLICIT")
        
        if not re.search(r'Option\s+Strict', text):
            text = 'Option Strict On\n' + text
            applied.append("VBNET.AUTOFIX.ADDED_OPTION_STRICT")
        
        # 6. Fix missing error handling
        if re.search(r'\b(Open|Close|Kill)\s+', text):
            text = re.sub(r'\b(Open|Close|Kill)\s+', r"' TODO: AUTOFIX add error handling -> \1 ", text)
            applied.append("VBNET.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 7. Fix missing Dispose calls
        if re.search(r'\bNew\s+', text):
            text = re.sub(r'\bNew\s+', r"' TODO: AUTOFIX ensure Dispose is called -> New ", text)
            applied.append("VBNET.AUTOFIX.DISPOSE_NOTE")
        
        # 8. Fix missing parameter types
        if re.search(r'Sub\s+\w+\s*\([^)]*\)', text):
            text = re.sub(r'Sub\s+(\w+)\s*\(([^)]*)\)', r"' TODO: AUTOFIX specify parameter types -> Sub \1(\2)", text)
            applied.append("VBNET.AUTOFIX.PARAMETER_TYPES_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = VbNetRepair()
