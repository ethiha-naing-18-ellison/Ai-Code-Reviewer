import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class ObjcRepair(RepairEngineBase):
    language = "objective-c"
    extensions = (".m", ".mm")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix NSLog statements (comment them out)
        if re.search(r'\bNSLog\s*\(', text):
            text = re.sub(r'\bNSLog\s*\(', r'// AUTOFIX: NSLog(', text)
            applied.append("OBJC.AUTOFIX.NSLOG_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s*\*\s*(\w+)', line):
                var_match = re.match(r'\s*(\w+)\s*\*\s*(\w+)', line)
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
                        applied.append("OBJC.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("OBJC.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing @autoreleasepool
        if re.search(r'\b(alloc|new)\s*\[', text):
            text = re.sub(r'\b(alloc|new)\s*\[', r'/* TODO: AUTOFIX consider @autoreleasepool */ \1 [', text)
            applied.append("OBJC.AUTOFIX.AUTORELEASEPOOL_NOTE")
        
        # 5. Fix force unwrapping
        if re.search(r'!', text):
            text = re.sub(r'(\w+)!', r'\1 /* TODO: AUTOFIX force unwrapping */', text)
            applied.append("OBJC.AUTOFIX.FORCE_UNWRAPPING_NOTE")
        
        # 6. Fix missing weak references
        if re.search(r'\b(strong|retain)\s+', text):
            text = re.sub(r'\b(strong|retain)\s+', r'/* TODO: AUTOFIX consider weak */ \1 ', text)
            applied.append("OBJC.AUTOFIX.WEAK_REFERENCE_NOTE")
        
        # 7. Fix missing @synthesize
        if re.search(r'@property\s+', text):
            text = re.sub(r'@property\s+', r'/* TODO: AUTOFIX consider @synthesize */ @property ', text)
            applied.append("OBJC.AUTOFIX.SYNTHESIZE_NOTE")
        
        # 8. Fix missing error handling
        if re.search(r'\b(init|alloc)\s*\[', text):
            text = re.sub(r'\b(init|alloc)\s*\[', r'/* TODO: AUTOFIX add error handling */ \1 [', text)
            applied.append("OBJC.AUTOFIX.ERROR_HANDLING_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = ObjcRepair()
