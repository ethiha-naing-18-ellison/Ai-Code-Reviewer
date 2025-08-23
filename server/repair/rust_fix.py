import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class RustRepair(RepairEngineBase):
    language = "rust"
    extensions = (".rs",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix println! statements (comment them out)
        if re.search(r'\bprintln!\s*\(', text):
            text = re.sub(r'\bprintln!\s*\(', r'// AUTOFIX: println!(', text)
            applied.append("RUST.AUTOFIX.PRINTLN_COMMENTED")
        
        # 2. Fix unused imports
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*use\s+', line):
                # Simple heuristic: check if the imported item is used
                use_match = re.match(r'\s*use\s+([^;]+);?', line)
                if use_match:
                    import_path = use_match.group(1)
                    item_name = import_path.split('::')[-1]
                    # Check if this item is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{item_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused import -> {line}"
                        applied.append("RUST.AUTOFIX.UNUSED_IMPORT_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*let\s+(\w+)', line):
                var_match = re.match(r'\s*let\s+(\w+)', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{var_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"// AUTOFIX: unused variable -> {line}"
                        applied.append("RUST.AUTOFIX.UNUSED_VAR_COMMENTED")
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
                not stripped.startswith('use') and
                not stripped.startswith('mod') and
                not stripped.startswith('pub') and
                not stripped.startswith('fn') and
                not stripped.startswith('struct') and
                not stripped.startswith('enum') and
                not stripped.startswith('impl') and
                not stripped.startswith('trait') and
                not stripped.startswith('if') and
                not stripped.startswith('for') and
                not stripped.startswith('while') and
                not stripped.startswith('match') and
                not stripped.startswith('let')):
                line = line + '; // AUTOFIX: added semicolon'
                applied.append("RUST.AUTOFIX.ADDED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 5. Fix unwrap() usage
        if re.search(r'\.unwrap\(\)', text):
            text = re.sub(r'\.unwrap\(\)', r'.expect("TODO: AUTOFIX handle error properly")', text)
            applied.append("RUST.AUTOFIX.UNWRAP_TO_EXPECT")
        
        # 6. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("RUST.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 7. Fix clone() usage
        if re.search(r'\.clone\(\)', text):
            text = re.sub(r'\.clone\(\)', r'/* TODO: AUTOFIX review clone usage */ .clone()', text)
            applied.append("RUST.AUTOFIX.CLONE_USAGE_NOTE")
        
        # 8. Fix unsafe blocks
        if re.search(r'\bunsafe\s*\{', text):
            text = re.sub(r'\bunsafe\s*\{', r'unsafe { // TODO: AUTOFIX review unsafe usage', text)
            applied.append("RUST.AUTOFIX.UNSAFE_USAGE_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = RustRepair()
