import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class CppRepair(RepairEngineBase):
    language = "cpp"
    extensions = (".c", ".cpp", ".cc", ".cxx", ".h", ".hpp", ".hxx")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix printf statements (comment them out)
        if re.search(r'\bprintf\s*\(', text):
            text = re.sub(r'\bprintf\s*\(', r'// AUTOFIX: printf(', text)
            applied.append("CPP.AUTOFIX.PRINTF_COMMENTED")
        
        # 2. Fix cout statements (comment them out)
        if re.search(r'\bcout\s*<<', text):
            text = re.sub(r'\bcout\s*<<', r'// AUTOFIX: cout <<', text)
            applied.append("CPP.AUTOFIX.COUT_COMMENTED")
        
        # 3. Fix unused includes
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*#include\s+', line):
                # Simple heuristic: check if the included header is used
                include_match = re.match(r'\s*#include\s+[<"]([^>"]+)[>"]', line)
                if include_match:
                    header_name = include_match.group(1).split('/')[-1].split('.')[0]
                    # Check if this header is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{header_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused include -> {line}"
                        applied.append("CPP.AUTOFIX.UNUSED_INCLUDE_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 4. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s+(\w+)\s*[=;]', line):
                var_match = re.match(r'\s*(\w+)\s+(\w+)\s*[=;]', line)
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
                        applied.append("CPP.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 5. Fix missing semicolons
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
                not stripped.startswith('#') and
                not stripped.startswith('if') and
                not stripped.startswith('for') and
                not stripped.startswith('while') and
                not stripped.startswith('switch') and
                not stripped.startswith('try') and
                not stripped.startswith('catch') and
                not stripped.startswith('else')):
                line = line + '; // AUTOFIX: added semicolon'
                applied.append("CPP.AUTOFIX.ADDED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 6. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("CPP.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 7. Fix raw pointers to smart pointers
        if re.search(r'\b(\w+)\s*\*\s+(\w+)\s*=\s*new\s+\1', text):
            text = re.sub(r'\b(\w+)\s*\*\s+(\w+)\s*=\s*new\s+\1', r'std::unique_ptr<\1> \2 = std::make_unique<\1>', text)
            applied.append("CPP.AUTOFIX.RAW_POINTER_TO_SMART")
        
        # 8. Fix C-style casts
        if re.search(r'\((\w+)\)\s*\w+', text):
            text = re.sub(r'\((\w+)\)\s*(\w+)', r'static_cast<\1>(\2)', text)
            applied.append("CPP.AUTOFIX.C_STYLE_CAST_TO_STATIC_CAST")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = CppRepair()
