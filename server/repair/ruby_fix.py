import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class RubyRepair(RepairEngineBase):
    language = "ruby"
    extensions = (".rb", ".erb", ".rake", ".gemspec", ".podspec")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix puts/print statements (comment them out)
        if re.search(r'\b(puts|print)\s+', text):
            text = re.sub(r'\b(puts|print)\s+', r'# AUTOFIX: \1 ', text)
            applied.append("RUBY.AUTOFIX.PUTS_PRINT_COMMENTED")
        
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
                        if other_line != line and re.search(rf'\b{var_name}\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("RUBY.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("RUBY.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix eval usage
        if re.search(r'\beval\s*\(', text):
            text = re.sub(r'\beval\s*\(', r'# AUTOFIX: eval(', text)
            applied.append("RUBY.AUTOFIX.EVAL_COMMENTED")
        
        # 5. Fix global variables
        if re.search(r'\$[A-Z]', text):
            text = re.sub(r'\$([A-Z]\w*)', r'# TODO: AUTOFIX global variable $\1', text)
            applied.append("RUBY.AUTOFIX.GLOBAL_VAR_NOTE")
        
        # 6. Fix instance variables without @
        if re.search(r'\b(\w+)\s*=\s*@\w+', text):
            text = re.sub(r'\b(\w+)\s*=\s*@(\w+)', r'# TODO: AUTOFIX consider attr_accessor :\2', text)
            applied.append("RUBY.AUTOFIX.ATTR_ACCESSOR_NOTE")
        
        # 7. Fix rescue without exception type
        if re.search(r'\brescue\s*$', text):
            text = re.sub(r'\brescue\s*$', r'rescue => e # TODO: AUTOFIX specify exception type', text)
            applied.append("RUBY.AUTOFIX.RESCUE_EXCEPTION_NOTE")
        
        # 8. Fix string interpolation
        if re.search(r'["\'][^"\']*#\{[^}]*\}[^"\']*["\']', text):
            text = re.sub(r'["\']([^"\']*)#\{([^}]*)\}([^"\']*)["\']', r'"\1#{\2}\3"', text)
            applied.append("RUBY.AUTOFIX.STRING_INTERPOLATION")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = RubyRepair()
