import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class RRepair(RepairEngineBase):
    language = "r"
    extensions = (".r", ".R")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix print statements (comment them out)
        if re.search(r'\bprint\s*\(', text):
            text = re.sub(r'\bprint\s*\(', r'# AUTOFIX: print(', text)
            applied.append("R.AUTOFIX.PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s*<-', line):
                var_match = re.match(r'\s*(\w+)\s*<-', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('.'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("R.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("R.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix global variables
        if re.search(r'\b(\w+)\s*<<-', text):
            text = re.sub(r'\b(\w+)\s*<<-', r'# TODO: AUTOFIX global assignment \1 <<-', text)
            applied.append("R.AUTOFIX.GLOBAL_ASSIGNMENT_NOTE")
        
        # 5. Fix missing library calls
        if re.search(r'\b(lm|glm|ggplot)\s*\(', text):
            text = re.sub(r'\b(lm|glm|ggplot)\s*\(', r'# TODO: AUTOFIX ensure library loaded -> \1(', text)
            applied.append("R.AUTOFIX.LIBRARY_CHECK_NOTE")
        
        # 6. Fix unquoted strings
        if re.search(r'\b(read\.csv|write\.csv)\s+[^"\s]', text):
            text = re.sub(r'\b(read\.csv|write\.csv)\s+([^"\s]+)', r'\1("\2")', text)
            applied.append("R.AUTOFIX.QUOTED_STRINGS")
        
        # 7. Fix missing error handling
        if re.search(r'\b(try|tryCatch)\s*\(', text):
            text = re.sub(r'\b(try|tryCatch)\s*\(', r'# TODO: AUTOFIX review error handling -> \1(', text)
            applied.append("R.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 8. Fix missing set.seed
        if re.search(r'\b(rnorm|runif|rbinom)\s*\(', text):
            text = re.sub(r'\b(rnorm|runif|rbinom)\s*\(', r'# TODO: AUTOFIX consider set.seed -> \1(', text)
            applied.append("R.AUTOFIX.RANDOM_SEED_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = RRepair()
