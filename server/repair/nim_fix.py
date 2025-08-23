import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class NimRepair(RepairEngineBase):
    language = "nim"
    extensions = (".nim",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix echo/print statements (comment them out)
        if re.search(r'\b(echo|print)\s+', text):
            text = re.sub(r'\b(echo|print)\s+', r'# AUTOFIX: \1 ', text)
            applied.append("NIM.AUTOFIX.ECHO_PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(var|let|const)\s+(\w+)', line):
                var_match = re.match(r'\s*(var|let|const)\s+(\w+)', line)
                if var_match:
                    var_name = var_match.group(2)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("NIM.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("NIM.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing type annotations
        if re.search(r'(var|let|const)\s+\w+\s*=', text):
            text = re.sub(r'((var|let|const)\s+\w+)\s*=', r'# TODO: AUTOFIX add type annotation -> \1: int =', text)
            applied.append("NIM.AUTOFIX.TYPE_ANNOTATION_NOTE")
        
        # 5. Fix missing error handling
        if re.search(r'\b(readFile|writeFile)\s*\(', text):
            text = re.sub(r'\b(readFile|writeFile)\s*\(', r'# TODO: AUTOFIX add error handling -> \1(', text)
            applied.append("NIM.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix missing documentation
        if re.search(r'proc\s+\w+', text):
            text = re.sub(r'(proc\s+\w+)', r'## TODO: AUTOFIX add documentation\n\1', text)
            applied.append("NIM.AUTOFIX.DOCUMENTATION_NOTE")
        
        # 7. Fix missing result type
        if re.search(r'proc\s+\w+\s*\([^)]*\)\s*:', text):
            text = re.sub(r'(proc\s+\w+\s*\([^)]*\))\s*:', r'\1: int: # TODO: AUTOFIX specify return type', text)
            applied.append("NIM.AUTOFIX.RETURN_TYPE_NOTE")
        
        # 8. Fix missing discard statements
        if re.search(r'(\w+)\s*\([^)]*\)$', text):
            text = re.sub(r'(\w+\s*\([^)]*\))$', r'discard \1 # TODO: AUTOFIX handle return value', text)
            applied.append("NIM.AUTOFIX.DISCARD_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = NimRepair()
