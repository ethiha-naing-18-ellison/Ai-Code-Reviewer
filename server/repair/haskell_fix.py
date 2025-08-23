import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class HaskellRepair(RepairEngineBase):
    language = "haskell"
    extensions = (".hs",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix putStrLn/print statements (comment them out)
        if re.search(r'\b(putStrLn|print)\s+', text):
            text = re.sub(r'\b(putStrLn|print)\s+', r'-- AUTOFIX: \1 ', text)
            applied.append("HASKELL.AUTOFIX.PUTSTRLN_PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s*::', line):
                var_match = re.match(r'\s*(\w+)\s*::', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"-- AUTOFIX: unused variable -> {line}"
                        applied.append("HASKELL.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'-- TODO: AUTOFIX magic number \1', text)
            applied.append("HASKELL.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix partial functions
        if re.search(r'\b(head|tail|last|init)\s+', text):
            text = re.sub(r'\b(head|tail|last|init)\s+', r'-- TODO: AUTOFIX partial function -> \1 ', text)
            applied.append("HASKELL.AUTOFIX.PARTIAL_FUNCTION_NOTE")
        
        # 5. Fix missing type signatures
        if re.search(r'^\s*\w+\s+\w+', text, re.MULTILINE):
            text = re.sub(r'^(\s*\w+\s+\w+)', r'-- TODO: AUTOFIX add type signature\n\1', text, flags=re.MULTILINE)
            applied.append("HASKELL.AUTOFIX.TYPE_SIGNATURE_NOTE")
        
        # 6. Fix unsafe functions
        if re.search(r'\b(unsafePerformIO|unsafeCoerce)\s+', text):
            text = re.sub(r'\b(unsafePerformIO|unsafeCoerce)\s+', r'-- TODO: AUTOFIX unsafe function -> \1 ', text)
            applied.append("HASKELL.AUTOFIX.UNSAFE_FUNCTION_NOTE")
        
        # 7. Fix missing error handling
        if re.search(r'\b(readFile|writeFile)\s+', text):
            text = re.sub(r'\b(readFile|writeFile)\s+', r'-- TODO: AUTOFIX add error handling -> \1 ', text)
            applied.append("HASKELL.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 8. Fix missing language pragmas
        if not re.search(r'\{-#\s+LANGUAGE\s+', text):
            text = '{-# LANGUAGE OverloadedStrings #-}\n' + text
            applied.append("HASKELL.AUTOFIX.ADDED_LANGUAGE_PRAGMA")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = HaskellRepair()
