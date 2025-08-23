import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class CSharpRepair(RepairEngineBase):
    language = "csharp"
    extensions = (".cs",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix Console.WriteLine (comment them out)
        if re.search(r'\bConsole\.(Write|WriteLine|WriteLine)\s*\(', text):
            text = re.sub(r'\bConsole\.(Write|WriteLine|WriteLine)\s*\(', r'// AUTOFIX: Console.\1(', text)
            applied.append("CS.AUTOFIX.CONSOLE_COMMENTED")
        
        # 2. Fix unused using statements
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*using\s+', line):
                # Simple heuristic: check if the imported namespace is used
                using_match = re.match(r'\s*using\s+([^;]+);?', line)
                if using_match:
                    namespace = using_match.group(1)
                    # Check if this namespace is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{namespace.split(".")[-1]}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused using -> {line}"
                        applied.append("CS.AUTOFIX.UNUSED_USING_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s+(\w+)\s*=', line):
                var_match = re.match(r'\s*(\w+)\s+(\w+)\s*=', line)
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
                        applied.append("CS.AUTOFIX.UNUSED_VAR_COMMENTED")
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
                not stripped.startswith('using') and
                not stripped.startswith('namespace') and
                not stripped.startswith('public') and
                not stripped.startswith('private') and
                not stripped.startswith('protected') and
                not stripped.startswith('internal') and
                not stripped.startswith('class') and
                not stripped.startswith('interface') and
                not stripped.startswith('enum') and
                not stripped.startswith('struct') and
                not stripped.startswith('if') and
                not stripped.startswith('for') and
                not stripped.startswith('while') and
                not stripped.startswith('switch') and
                not stripped.startswith('try') and
                not stripped.startswith('catch') and
                not stripped.startswith('finally') and
                not stripped.startswith('else')):
                line = line + '; // AUTOFIX: added semicolon'
                applied.append("CS.AUTOFIX.ADDED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 5. Fix broad exception catching
        if re.search(r'catch\s*\(\s*Exception\s+', text):
            text = re.sub(r'catch\s*\(\s*Exception\s+(\w+)', r'catch (Exception \1) { // TODO: AUTOFIX narrow exception type', text)
            applied.append("CS.AUTOFIX.BROAD_EXCEPTION_NOTE")
        
        # 6. Fix string concatenation with StringBuilder
        if re.search(r'string\s+\w+\s*=\s*["\'][^"\']*["\']\s*\+\s*', text):
            lines = text.split('\n')
            new_lines = []
            for line in lines:
                if re.search(r'string\s+(\w+)\s*=\s*["\'][^"\']*["\']\s*\+\s*', line):
                    var_name = re.search(r'string\s+(\w+)\s*=', line).group(1)
                    line = f"// AUTOFIX: consider StringBuilder for {var_name} -> {line}"
                    applied.append("CS.AUTOFIX.STRING_CONCAT_NOTE")
                new_lines.append(line)
            text = '\n'.join(new_lines)
        
        # 7. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("CS.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 8. Fix var usage for better readability
        if re.search(r'(\w+)\s+(\w+)\s*=\s*new\s+\1\s*\(', text):
            text = re.sub(r'(\w+)\s+(\w+)\s*=\s*new\s+\1\s*\(', r'var \2 = new \1(', text)
            applied.append("CS.AUTOFIX.VAR_USAGE")
        
        # 9. Fix null checks
        if re.search(r'(\w+)\s*!=\s*null\s*&&\s*\1\.', text):
            text = re.sub(r'(\w+)\s*!=\s*null\s*&&\s*\1\.', r'\1?.', text)
            applied.append("CS.AUTOFIX.NULL_CONDITIONAL")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = CSharpRepair()
