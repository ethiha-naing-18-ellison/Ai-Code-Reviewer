import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class MatlabRepair(RepairEngineBase):
    language = "matlab"
    extensions = (".m",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix disp/fprintf statements (comment them out)
        if re.search(r'\b(disp|fprintf)\s*\(', text):
            text = re.sub(r'\b(disp|fprintf)\s*\(', r'% AUTOFIX: \1(', text)
            applied.append("MATLAB.AUTOFIX.DISP_FPRINTF_COMMENTED")
        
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
                        applied.append("MATLAB.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'% TODO: AUTOFIX magic number \1', text)
            applied.append("MATLAB.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix global variables
        if re.search(r'\bglobal\s+', text):
            text = re.sub(r'\bglobal\s+', r'% TODO: AUTOFIX avoid global variables -> global ', text)
            applied.append("MATLAB.AUTOFIX.GLOBAL_VAR_NOTE")
        
        # 5. Fix missing semicolons
        if re.search(r'(\w+)\s*=\s*[^;]+$', text):
            text = re.sub(r'(\w+)\s*=\s*([^;]+)$', r'\1 = \2; % AUTOFIX: added semicolon', text)
            applied.append("MATLAB.AUTOFIX.ADDED_SEMICOLON")
        
        # 6. Fix missing error handling
        if re.search(r'\b(load|save|fopen|fclose)\s*\(', text):
            text = re.sub(r'\b(load|save|fopen|fclose)\s*\(', r'% TODO: AUTOFIX add error handling -> \1(', text)
            applied.append("MATLAB.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 7. Fix missing clear statements
        if re.search(r'\b(zeros|ones|eye)\s*\(', text):
            text = re.sub(r'\b(zeros|ones|eye)\s*\(', r'% TODO: AUTOFIX consider preallocation -> \1(', text)
            applied.append("MATLAB.AUTOFIX.PREALLOCATION_NOTE")
        
        # 8. Fix missing function documentation
        if re.search(r'^function\s+', text, re.MULTILINE):
            text = re.sub(r'^(function\s+)', r'% TODO: AUTOFIX add function documentation\n\1', text, flags=re.MULTILINE)
            applied.append("MATLAB.AUTOFIX.FUNCTION_DOC_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = MatlabRepair()
