import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class SwiftRepair(RepairEngineBase):
    language = "swift"
    extensions = (".swift",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix print statements (comment them out)
        if re.search(r'\bprint\s*\(', text):
            text = re.sub(r'\bprint\s*\(', r'// AUTOFIX: print(', text)
            applied.append("SWIFT.AUTOFIX.PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(var|let)\s+(\w+)', line):
                var_match = re.match(r'\s*(var|let)\s+(\w+)', line)
                if var_match:
                    var_name = var_match.group(2)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{var_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"// AUTOFIX: unused variable -> {line}"
                        applied.append("SWIFT.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix force unwrapping
        if re.search(r'!', text):
            text = re.sub(r'(\w+)!', r'\1 /* TODO: AUTOFIX force unwrapping */', text)
            applied.append("SWIFT.AUTOFIX.FORCE_UNWRAPPING_NOTE")
        
        # 4. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("SWIFT.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 5. Fix implicitly unwrapped optionals
        if re.search(r'(\w+)\s*:\s*(\w+)!', text):
            text = re.sub(r'(\w+)\s*:\s*(\w+)!', r'\1: \2? /* TODO: AUTOFIX implicitly unwrapped optional */', text)
            applied.append("SWIFT.AUTOFIX.IMPLICITLY_UNWRAPPED_OPTIONAL_NOTE")
        
        # 6. Fix force casting
        if re.search(r'as!\s+', text):
            text = re.sub(r'as!\s+', r'as? /* TODO: AUTOFIX force casting */ ', text)
            applied.append("SWIFT.AUTOFIX.FORCE_CASTING_NOTE")
        
        # 7. Fix try! usage
        if re.search(r'\btry!\s+', text):
            text = re.sub(r'\btry!\s+', r'try /* TODO: AUTOFIX force try */ ', text)
            applied.append("SWIFT.AUTOFIX.FORCE_TRY_NOTE")
        
        # 8. Fix weak self in closures
        if re.search(r'\[weak self\]', text):
            text = re.sub(r'\[weak self\]', r'[weak self] /* TODO: AUTOFIX review weak self usage */', text)
            applied.append("SWIFT.AUTOFIX.WEAK_SELF_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = SwiftRepair()
