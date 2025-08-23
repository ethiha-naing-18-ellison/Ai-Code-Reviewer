import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class GroovyRepair(RepairEngineBase):
    language = "groovy"
    extensions = (".groovy", ".gvy")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix println/print statements (comment them out)
        if re.search(r'\b(println|print)\s*\(', text):
            text = re.sub(r'\b(println|print)\s*\(', r'// AUTOFIX: \1(', text)
            applied.append("GROOVY.AUTOFIX.PRINTLN_PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(def|String|int|boolean)\s+(\w+)', line):
                var_match = re.match(r'\s*(def|String|int|boolean)\s+(\w+)', line)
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
                        applied.append("GROOVY.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'// TODO: AUTOFIX magic number \1', text)
            applied.append("GROOVY.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing semicolons
        if re.search(r'(\w+)\s*=\s*[^;]+$', text):
            text = re.sub(r'(\w+)\s*=\s*([^;]+)$', r'\1 = \2; // AUTOFIX: added semicolon', text)
            applied.append("GROOVY.AUTOFIX.ADDED_SEMICOLON")
        
        # 5. Fix missing error handling
        if re.search(r'\b(new\s+File|file\.read|file\.write)\s*\(', text):
            text = re.sub(r'\b(new\s+File|file\.read|file\.write)\s*\(', r'// TODO: AUTOFIX add error handling -> \1(', text)
            applied.append("GROOVY.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix missing type declarations
        if re.search(r'def\s+(\w+)', text):
            text = re.sub(r'def\s+(\w+)', r'// TODO: AUTOFIX specify type -> def \1', text)
            applied.append("GROOVY.AUTOFIX.TYPE_DECLARATION_NOTE")
        
        # 7. Fix missing null checks
        if re.search(r'(\w+)\.(\w+)\s*\(', text):
            text = re.sub(r'(\w+)\.(\w+)\s*\(', r'// TODO: AUTOFIX add null check -> \1.\2(', text)
            applied.append("GROOVY.AUTOFIX.NULL_CHECK_NOTE")
        
        # 8. Fix missing package declaration
        if not re.search(r'package\s+', text):
            text = 'package com.example\n\n' + text
            applied.append("GROOVY.AUTOFIX.ADDED_PACKAGE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = GroovyRepair()
