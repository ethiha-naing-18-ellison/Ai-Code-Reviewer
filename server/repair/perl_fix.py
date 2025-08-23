import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class PerlRepair(RepairEngineBase):
    language = "perl"
    extensions = (".pl", ".pm")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix print statements (comment them out)
        if re.search(r'\bprint\s+', text):
            text = re.sub(r'\bprint\s+', r'# AUTOFIX: print ', text)
            applied.append("PERL.AUTOFIX.PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*my\s+\$(\w+)', line):
                var_match = re.match(r'\s*my\s+\$(\w+)', line)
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
                        applied.append("PERL.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("PERL.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix global variables
        if re.search(r'\$([A-Z]\w*)', text):
            text = re.sub(r'\$([A-Z]\w*)', r'# TODO: AUTOFIX global variable $\1', text)
            applied.append("PERL.AUTOFIX.GLOBAL_VAR_NOTE")
        
        # 5. Fix bareword filehandles
        if re.search(r'\b(open|close|print)\s+(\w+)\b', text):
            text = re.sub(r'\b(open|close|print)\s+(\w+)\b', r'\1 \2 # TODO: AUTOFIX use filehandle reference', text)
            applied.append("PERL.AUTOFIX.BAREWORD_FILEHANDLE_NOTE")
        
        # 6. Fix unquoted strings
        if re.search(r'\b(use|require)\s+(\w+)', text):
            text = re.sub(r'\b(use|require)\s+(\w+)', r'\1 "\2"', text)
            applied.append("PERL.AUTOFIX.UNQUOTED_STRING")
        
        # 7. Fix missing strict/warnings
        if not re.search(r'use\s+strict', text):
            text = 'use strict;\n' + text
            applied.append("PERL.AUTOFIX.ADDED_STRICT")
        
        if not re.search(r'use\s+warnings', text):
            text = 'use warnings;\n' + text
            applied.append("PERL.AUTOFIX.ADDED_WARNINGS")
        
        # 8. Fix regex without /o flag
        if re.search(r'/\w+/', text):
            text = re.sub(r'/(\w+)/', r'/\1/o', text)
            applied.append("PERL.AUTOFIX.REGEX_O_FLAG")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = PerlRepair()
