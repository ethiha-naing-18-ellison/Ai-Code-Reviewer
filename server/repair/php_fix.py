import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class PhpRepair(RepairEngineBase):
    language = "php"
    extensions = (".php", ".phtml", ".php3", ".php4", ".php5", ".php7", ".phps")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix echo/print statements (comment them out)
        if re.search(r'\b(echo|print)\s+', text):
            text = re.sub(r'\b(echo|print)\s+', r'// AUTOFIX: \1 ', text)
            applied.append("PHP.AUTOFIX.ECHO_PRINT_COMMENTED")
        
        # 2. Fix var_dump statements (comment them out)
        if re.search(r'\bvar_dump\s*\(', text):
            text = re.sub(r'\bvar_dump\s*\(', r'// AUTOFIX: var_dump(', text)
            applied.append("PHP.AUTOFIX.VAR_DUMP_COMMENTED")
        
        # 3. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*\$(\w+)\s*=', line):
                var_match = re.match(r'\s*\$(\w+)\s*=', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\${var_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"// AUTOFIX: unused variable -> {line}"
                        applied.append("PHP.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 4. Fix missing semicolons
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            stripped = line.strip()
            if (stripped and 
                not stripped.endswith(';') and 
                not stripped.endswith('{') and 
                not stripped.endswith('}') and
                not stripped.startswith('//') and
                not stripped.startswith('/*') and
                not stripped.startswith('*') and
                not stripped.startswith('<?php') and
                not stripped.startswith('<?=') and
                not stripped.startswith('<?') and
                not stripped.startswith('?>') and
                not stripped.startswith('function') and
                not stripped.startswith('class') and
                not stripped.startswith('interface') and
                not stripped.startswith('trait') and
                not stripped.startswith('namespace') and
                not stripped.startswith('use') and
                not stripped.startswith('if') and
                not stripped.startswith('for') and
                not stripped.startswith('while') and
                not stripped.startswith('foreach') and
                not stripped.startswith('switch') and
                not stripped.startswith('try') and
                not stripped.startswith('catch') and
                not stripped.startswith('finally') and
                not stripped.startswith('else')):
                line = line + '; // AUTOFIX: added semicolon'
                applied.append("PHP.AUTOFIX.ADDED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 5. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("PHP.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 6. Fix error suppression
        if re.search(r'@\w+', text):
            text = re.sub(r'@(\w+)', r'/* TODO: AUTOFIX error suppression */ @\1', text)
            applied.append("PHP.AUTOFIX.ERROR_SUPPRESSION_NOTE")
        
        # 7. Fix SQL injection vulnerabilities
        if re.search(r'\$_(GET|POST|REQUEST)\s*\[', text):
            text = re.sub(r'\$_(GET|POST|REQUEST)\s*\[', r'/* TODO: AUTOFIX sanitize input */ $_\1[', text)
            applied.append("PHP.AUTOFIX.SQL_INJECTION_NOTE")
        
        # 8. Fix deprecated functions
        deprecated_functions = ['mysql_', 'ereg_', 'split', 'mcrypt_']
        for func in deprecated_functions:
            if re.search(rf'\b{func}', text):
                text = re.sub(rf'\b({func}\w+)', r'/* TODO: AUTOFIX deprecated function */ \1', text)
                applied.append("PHP.AUTOFIX.DEPRECATED_FUNCTION_NOTE")
        
        # 9. Fix loose comparison
        if re.search(r'\s==\s', text):
            text = re.sub(r'\s==\s', ' === ', text)
            applied.append("PHP.AUTOFIX.LOOSE_COMPARISON_TO_STRICT")
        
        if re.search(r'\s!=\s', text):
            text = re.sub(r'\s!=\s', ' !== ', text)
            applied.append("PHP.AUTOFIX.LOOSE_INEQUALITY_TO_STRICT")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = PhpRepair()
