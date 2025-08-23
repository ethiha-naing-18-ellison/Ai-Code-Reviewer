import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class BashRepair(RepairEngineBase):
    language = "bash"
    extensions = (".sh", ".bash")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix echo statements (comment them out)
        if re.search(r'\becho\s+', text):
            text = re.sub(r'\becho\s+', r'# AUTOFIX: echo ', text)
            applied.append("BASH.AUTOFIX.ECHO_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)=', line):
                var_match = re.match(r'\s*(\w+)=', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\$' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("BASH.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("BASH.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix unquoted variables
        if re.search(r'\$(\w+)', text):
            text = re.sub(r'\$(\w+)', r'"$\1"', text)
            applied.append("BASH.AUTOFIX.QUOTED_VARIABLES")
        
        # 5. Fix missing shebang
        if not re.match(r'^#!', text):
            text = '#!/bin/bash\n' + text
            applied.append("BASH.AUTOFIX.ADDED_SHEBANG")
        
        # 6. Fix missing set -euo pipefail
        if not re.search(r'set\s+-euo\s+pipefail', text):
            text = 'set -euo pipefail\n' + text
            applied.append("BASH.AUTOFIX.ADDED_STRICT_MODE")
        
        # 7. Fix command substitution without quotes
        if re.search(r'\$\([^)]+\)', text):
            text = re.sub(r'\$\(([^)]+)\)', r'"$(\1)"', text)
            applied.append("BASH.AUTOFIX.QUOTED_COMMAND_SUBSTITUTION")
        
        # 8. Fix unquoted filenames
        if re.search(r'\b(cd|ls|cat|grep|find)\s+[^"\s]', text):
            text = re.sub(r'\b(cd|ls|cat|grep|find)\s+([^"\s]+)', r'\1 "\2"', text)
            applied.append("BASH.AUTOFIX.QUOTED_FILENAMES")
        
        # 9. Fix missing error handling
        if re.search(r'\b(rm|cp|mv)\s+', text):
            text = re.sub(r'\b(rm|cp|mv)\s+', r'# TODO: AUTOFIX add error handling -> \1 ', text)
            applied.append("BASH.AUTOFIX.ERROR_HANDLING_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = BashRepair()
