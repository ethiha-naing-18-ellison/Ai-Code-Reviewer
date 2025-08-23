import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class CrystalRepair(RepairEngineBase):
    language = "crystal"
    extensions = (".cr",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix puts/print statements (comment them out)
        if re.search(r'\b(puts|print)\s+', text):
            text = re.sub(r'\b(puts|print)\s+', r'# AUTOFIX: \1 ', text)
            applied.append("CRYSTAL.AUTOFIX.PUTS_PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s*=', line):
                var_match = re.match(r'\s*(\w+)\s*=', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("CRYSTAL.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("CRYSTAL.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing type annotations
        if re.search(r'def\s+\w+\s*\([^)]*\)', text):
            text = re.sub(r'(def\s+\w+\s*\([^)]*\))', r'\1 : String # TODO: AUTOFIX add return type', text)
            applied.append("CRYSTAL.AUTOFIX.TYPE_ANNOTATION_NOTE")
        
        # 5. Fix missing error handling
        if re.search(r'\b(File\.read|File\.write)\s*\(', text):
            text = re.sub(r'\b(File\.read|File\.write)\s*\(', r'# TODO: AUTOFIX add error handling -> \1(', text)
            applied.append("CRYSTAL.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix missing nil checks
        if re.search(r'(\w+)\.(\w+)\s*\(', text):
            text = re.sub(r'(\w+)\.(\w+)\s*\(', r'# TODO: AUTOFIX add nil check -> \1.\2(', text)
            applied.append("CRYSTAL.AUTOFIX.NIL_CHECK_NOTE")
        
        # 7. Fix missing documentation
        if re.search(r'def\s+\w+', text):
            text = re.sub(r'(def\s+\w+)', r'# TODO: AUTOFIX add documentation\n\1', text)
            applied.append("CRYSTAL.AUTOFIX.DOCUMENTATION_NOTE")
        
        # 8. Fix missing require statements
        if re.search(r'\b(puts|File|Array|String)\b', text) and not re.search(r'require\s+', text):
            text = 'require "file"\n' + text
            applied.append("CRYSTAL.AUTOFIX.ADDED_REQUIRE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = CrystalRepair()
