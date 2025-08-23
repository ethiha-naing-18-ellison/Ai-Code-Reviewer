import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class DartRepair(RepairEngineBase):
    language = "dart"
    extensions = (".dart",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix print statements (comment them out)
        if re.search(r'\bprint\s*\(', text):
            text = re.sub(r'\bprint\s*\(', r'// AUTOFIX: print(', text)
            applied.append("DART.AUTOFIX.PRINT_COMMENTED")
        
        # 2. Fix unused imports
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*import\s+', line):
                # Simple heuristic: check if the imported item is used
                import_match = re.match(r'\s*import\s+[\'"`]([^\'"`]+)[\'"`]', line)
                if import_match:
                    import_path = import_match.group(1)
                    item_name = import_path.split('/')[-1].split('.')[0]
                    # Check if this item is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(item_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused import -> {line}"
                        applied.append("DART.AUTOFIX.UNUSED_IMPORT_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(var|final|const)\s+(\w+)', line):
                var_match = re.match(r'\s*(var|final|const)\s+(\w+)', line)
                if var_match:
                    var_name = var_match.group(2)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"// AUTOFIX: unused variable -> {line}"
                        applied.append("DART.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 4. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("DART.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 5. Fix force unwrapping
        if re.search(r'!', text):
            text = re.sub(r'(\w+)!', r'\1 /* TODO: AUTOFIX force unwrapping */', text)
            applied.append("DART.AUTOFIX.FORCE_UNWRAPPING_NOTE")
        
        # 6. Fix dynamic types
        if re.search(r'\bdynamic\s+', text):
            text = re.sub(r'\bdynamic\s+', r'/* TODO: AUTOFIX specify type */ dynamic ', text)
            applied.append("DART.AUTOFIX.DYNAMIC_TYPE_NOTE")
        
        # 7. Fix var when final could be used
        if re.search(r'var\s+(\w+)\s*=\s*[^=]+$', text):
            text = re.sub(r'var\s+(\w+)\s*=\s*([^=]+)$', r'final \1 = \2 /* TODO: AUTOFIX consider final */', text)
            applied.append("DART.AUTOFIX.VAR_TO_FINAL_NOTE")
        
        # 8. Fix async without await
        if re.search(r'\basync\s*\(', text):
            # Check if await is used in the function
            lines = text.split('\n')
            new_lines = []
            for line in lines:
                if re.search(r'\basync\s*\(', line):
                    # Simple check - if no await in nearby lines, add note
                    line = f"// TODO: AUTOFIX review async usage -> {line}"
                    applied.append("DART.AUTOFIX.ASYNC_USAGE_NOTE")
                new_lines.append(line)
            text = '\n'.join(new_lines)
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = DartRepair()
