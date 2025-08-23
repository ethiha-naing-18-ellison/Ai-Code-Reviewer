import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class ScalaRepair(RepairEngineBase):
    language = "scala"
    extensions = (".scala",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix println statements (comment them out)
        if re.search(r'\bprintln\s*\(', text):
            text = re.sub(r'\bprintln\s*\(', r'// AUTOFIX: println(', text)
            applied.append("SCALA.AUTOFIX.PRINTLN_COMMENTED")
        
        # 2. Fix unused imports
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*import\s+', line):
                # Simple heuristic: check if the imported item is used
                import_match = re.match(r'\s*import\s+([^;]+)', line)
                if import_match:
                    import_path = import_match.group(1)
                    item_name = import_path.split('.')[-1]
                    # Check if this item is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{item_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused import -> {line}"
                        applied.append("SCALA.AUTOFIX.UNUSED_IMPORT_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(val|var)\s+(\w+)', line):
                var_match = re.match(r'\s*(val|var)\s+(\w+)', line)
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
                        applied.append("SCALA.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 4. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("SCALA.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 5. Fix mutable collections
        if re.search(r'ArrayBuffer|ListBuffer|mutable\.', text):
            text = re.sub(r'(ArrayBuffer|ListBuffer|mutable\.)', r'/* TODO: AUTOFIX consider immutable */ \1', text)
            applied.append("SCALA.AUTOFIX.MUTABLE_COLLECTION_NOTE")
        
        # 6. Fix var when val could be used
        if re.search(r'var\s+(\w+)\s*=\s*[^=]+$', text):
            text = re.sub(r'var\s+(\w+)\s*=\s*([^=]+)$', r'val \1 = \2 /* TODO: AUTOFIX consider val */', text)
            applied.append("SCALA.AUTOFIX.VAR_TO_VAL_NOTE")
        
        # 7. Fix null usage
        if re.search(r'\bnull\b', text):
            text = re.sub(r'\bnull\b', r'None /* TODO: AUTOFIX consider Option */', text)
            applied.append("SCALA.AUTOFIX.NULL_TO_OPTION_NOTE")
        
        # 8. Fix return statements
        if re.search(r'\breturn\s+', text):
            text = re.sub(r'\breturn\s+', r'/* TODO: AUTOFIX functional style */ return ', text)
            applied.append("SCALA.AUTOFIX.RETURN_STATEMENT_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = ScalaRepair()
