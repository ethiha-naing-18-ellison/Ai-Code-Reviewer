import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class JavaScriptTypeScriptRepair(RepairEngineBase):
    language = "javascript"
    extensions = (".js", ".jsx", ".ts", ".tsx")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix console.log statements (comment them out)
        if re.search(r'\bconsole\.(log|debug|info|warn|error)\s*\(', text):
            text = re.sub(r'\bconsole\.(log|debug|info|warn|error)\s*\(', r'// AUTOFIX: console.\1(', text)
            applied.append("JS.AUTOFIX.CONSOLE_COMMENTED")
        
        # 2. Fix var -> const/let
        if re.search(r'\bvar\s+', text):
            # Simple heuristic: if reassigned, use let, otherwise const
            lines = text.split('\n')
            new_lines = []
            for line in lines:
                if re.match(r'\s*var\s+(\w+)\s*=', line):
                    var_name = re.match(r'\s*var\s+(\w+)\s*=', line).group(1)
                    # Check if this variable is reassigned later
                    reassigned = False
                    for other_line in lines:
                        if re.search(rf'\b{var_name}\s*=', other_line) and other_line != line:
                            reassigned = True
                            break
                    if reassigned:
                        new_line = re.sub(r'\bvar\b', 'let', line)
                    else:
                        new_line = re.sub(r'\bvar\b', 'const', line)
                    new_lines.append(new_line)
                    applied.append("JS.AUTOFIX.VAR_TO_CONST_LET")
                else:
                    new_lines.append(line)
            text = '\n'.join(new_lines)
        
        # 3. Fix == to === and != to !==
        if re.search(r'\s==\s', text):
            text = re.sub(r'\s==\s', ' === ', text)
            applied.append("JS.AUTOFIX.EQUALITY_STRICT")
        
        if re.search(r'\s!=\s', text):
            text = re.sub(r'\s!=\s', ' !== ', text)
            applied.append("JS.AUTOFIX.INEQUALITY_STRICT")
        
        # 4. Fix eval() usage
        if re.search(r'\beval\s*\(', text):
            text = re.sub(r'\beval\s*\(', '// AUTOFIX: eval(', text)
            applied.append("JS.AUTOFIX.EVAL_COMMENTED")
        
        # 5. Fix innerHTML to textContent for security
        if re.search(r'\.innerHTML\s*=', text):
            text = re.sub(r'\.innerHTML\s*=', '.textContent = ', text)
            applied.append("JS.AUTOFIX.INNERHTML_TO_TEXTCONTENT")
        
        # 6. Fix unused variables (simple heuristic)
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations that might be unused
            if re.match(r'\s*(const|let|var)\s+(\w+)\s*=', line):
                var_name = re.match(r'\s*(const|let|var)\s+(\w+)\s*=', line).group(2)
                # Skip if it's used elsewhere
                used_elsewhere = False
                for other_line in lines:
                    if other_line != line and re.search(rf'\b{var_name}\b', other_line):
                        used_elsewhere = True
                        break
                if not used_elsewhere:
                    line = f"// AUTOFIX: unused variable -> {line}"
                    applied.append("JS.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 7. Fix missing semicolons (simple cases)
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
                not stripped.startswith('import') and
                not stripped.startswith('export') and
                not stripped.startswith('function') and
                not stripped.startswith('if') and
                not stripped.startswith('for') and
                not stripped.startswith('while') and
                not stripped.startswith('switch') and
                not stripped.startswith('try') and
                not stripped.startswith('catch') and
                not stripped.startswith('finally') and
                not stripped.startswith('class') and
                not stripped.startswith('const') and
                not stripped.startswith('let') and
                not stripped.startswith('var')):
                line = line + '; // AUTOFIX: added semicolon'
                applied.append("JS.AUTOFIX.ADDED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 8. Fix template literals for string concatenation
        if re.search(r'["\'][^"\']*"\s*\+\s*["\'][^"\']*["\']', text):
            text = re.sub(r'["\']([^"\']*)["\']\s*\+\s*["\']([^"\']*)["\']', r'`\1\2`', text)
            applied.append("JS.AUTOFIX.STRING_CONCAT_TO_TEMPLATE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = JavaScriptTypeScriptRepair()
