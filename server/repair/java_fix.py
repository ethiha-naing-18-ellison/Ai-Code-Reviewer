import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class JavaRepair(RepairEngineBase):
    language = "java"
    extensions = (".java",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix System.out.println (comment them out)
        if re.search(r'\bSystem\.out\.(print|println|printf)\s*\(', text):
            text = re.sub(r'\bSystem\.out\.(print|println|printf)\s*\(', r'// AUTOFIX: System.out.\1(', text)
            applied.append("JAVA.AUTOFIX.SYSTEM_OUT_COMMENTED")
        
        # 2. Fix raw types (add generic type parameters)
        if re.search(r'\bList\s+', text):
            text = re.sub(r'\bList\s+(\w+)', r'List<Object> \1', text)
            applied.append("JAVA.AUTOFIX.RAW_TYPE_GENERIC")
        
        if re.search(r'\bMap\s+', text):
            text = re.sub(r'\bMap\s+(\w+)', r'Map<Object, Object> \1', text)
            applied.append("JAVA.AUTOFIX.RAW_TYPE_GENERIC")
        
        if re.search(r'\bSet\s+', text):
            text = re.sub(r'\bSet\s+(\w+)', r'Set<Object> \1', text)
            applied.append("JAVA.AUTOFIX.RAW_TYPE_GENERIC")
        
        # 3. Fix unused imports
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*import\s+', line):
                # Simple heuristic: check if the imported class is used
                import_match = re.match(r'\s*import\s+([^;]+);?', line)
                if import_match:
                    import_path = import_match.group(1)
                    class_name = import_path.split('.')[-1]
                    # Check if this class is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{class_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused import -> {line}"
                        applied.append("JAVA.AUTOFIX.UNUSED_IMPORT_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 4. Fix unused variables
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
                        applied.append("JAVA.AUTOFIX.UNUSED_VAR_COMMENTED")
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
                not stripped.startswith('import') and
                not stripped.startswith('package') and
                not stripped.startswith('public') and
                not stripped.startswith('private') and
                not stripped.startswith('protected') and
                not stripped.startswith('class') and
                not stripped.startswith('interface') and
                not stripped.startswith('enum') and
                not stripped.startswith('if') and
                not stripped.startswith('for') and
                not stripped.startswith('while') and
                not stripped.startswith('switch') and
                not stripped.startswith('try') and
                not stripped.startswith('catch') and
                not stripped.startswith('finally') and
                not stripped.startswith('else')):
                line = line + '; // AUTOFIX: added semicolon'
                applied.append("JAVA.AUTOFIX.ADDED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 6. Fix broad exception catching
        if re.search(r'catch\s*\(\s*Exception\s+', text):
            text = re.sub(r'catch\s*\(\s*Exception\s+(\w+)', r'catch (Exception \1) { // TODO: AUTOFIX narrow exception type', text)
            applied.append("JAVA.AUTOFIX.BROAD_EXCEPTION_NOTE")
        
        # 7. Fix String concatenation with StringBuilder
        if re.search(r'String\s+\w+\s*=\s*["\'][^"\']*["\']\s*\+\s*', text):
            # Simple heuristic: replace with StringBuilder for multiple concatenations
            lines = text.split('\n')
            new_lines = []
            for line in lines:
                if re.search(r'String\s+(\w+)\s*=\s*["\'][^"\']*["\']\s*\+\s*', line):
                    var_name = re.search(r'String\s+(\w+)\s*=', line).group(1)
                    line = f"// AUTOFIX: consider StringBuilder for {var_name} -> {line}"
                    applied.append("JAVA.AUTOFIX.STRING_CONCAT_NOTE")
                new_lines.append(line)
            text = '\n'.join(new_lines)
        
        # 8. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("JAVA.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = JavaRepair()
