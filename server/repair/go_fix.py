import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class GoRepair(RepairEngineBase):
    language = "go"
    extensions = (".go",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix fmt.Println statements (comment them out)
        if re.search(r'\bfmt\.Print(ln|f?)\s*\(', text):
            text = re.sub(r'\bfmt\.Print(ln|f?)\s*\(', r'// AUTOFIX: fmt.Print\1(', text)
            applied.append("GO.AUTOFIX.FMT_PRINT_COMMENTED")
        
        # 2. Fix unused imports
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            if re.match(r'\s*import\s+', line):
                # Simple heuristic: check if the imported package is used
                import_match = re.match(r'\s*import\s+["`]([^"`]+)["`]', line)
                if import_match:
                    package_name = import_match.group(1).split('/')[-1]
                    # Check if this package is used elsewhere in the code
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(rf'\b{package_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere:
                        line = f"// AUTOFIX: unused import -> {line}"
                        applied.append("GO.AUTOFIX.UNUSED_IMPORT_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*(\w+)\s*:?=\s*', line):
                var_match = re.match(r'\s*(\w+)\s*:?=\s*', line)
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
                        applied.append("GO.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 4. Fix missing semicolons (Go doesn't need them but some people add them)
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            stripped = line.strip()
            if (stripped and 
                stripped.endswith(';') and
                not stripped.startswith('//') and
                not stripped.startswith('/*') and
                not stripped.startswith('*')):
                line = line[:-1] + ' // AUTOFIX: removed unnecessary semicolon'
                applied.append("GO.AUTOFIX.REMOVED_SEMICOLON")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 5. Fix error handling
        if re.search(r'\bif\s+err\s*!=\s*nil\s*\{', text):
            text = re.sub(r'\bif\s+err\s*!=\s*nil\s*\{', r'if err != nil { // TODO: AUTOFIX handle error properly', text)
            applied.append("GO.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'/* TODO: AUTOFIX magic number */ \1', text)
            applied.append("GO.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 7. Fix defer statements
        if re.search(r'\bdefer\s+', text):
            # Check if defer is used properly
            lines = text.split('\n')
            new_lines = []
            for line in lines:
                if re.search(r'\bdefer\s+', line):
                    if not re.search(r'\bdefer\s+\w+\.Close\(\)', line):
                        line = f"// TODO: AUTOFIX review defer usage -> {line}"
                        applied.append("GO.AUTOFIX.DEFER_USAGE_NOTE")
                new_lines.append(line)
            text = '\n'.join(new_lines)
        
        # 8. Fix package naming
        if re.search(r'package\s+main', text):
            # Check if this should be a library package
            if not re.search(r'func\s+main\s*\(', text):
                text = re.sub(r'package\s+main', r'// TODO: AUTOFIX consider library package name -> package main', text)
                applied.append("GO.AUTOFIX.PACKAGE_NAMING_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = GoRepair()
