import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class ClojureRepair(RepairEngineBase):
    language = "clojure"
    extensions = (".clj", ".cljs", ".cljc")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix println/print statements (comment them out)
        if re.search(r'\b(println|print)\s+', text):
            text = re.sub(r'\b(println|print)\s+', r';; AUTOFIX: \1 ', text)
            applied.append("CLOJURE.AUTOFIX.PRINTLN_PRINT_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*\(let\s*\[(\w+)', line):
                var_match = re.match(r'\s*\(let\s*\[(\w+)', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f";; AUTOFIX: unused variable -> {line}"
                        applied.append("CLOJURE.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r';; TODO: AUTOFIX magic number \1', text)
            applied.append("CLOJURE.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix missing defn documentation
        if re.search(r'\(defn\s+\w+', text):
            text = re.sub(r'(\(defn\s+\w+)', r';; TODO: AUTOFIX add docstring\n\1', text)
            applied.append("CLOJURE.AUTOFIX.DOCSTRING_NOTE")
        
        # 5. Fix missing error handling
        if re.search(r'\b(slurp|spit)\s+', text):
            text = re.sub(r'\b(slurp|spit)\s+', r';; TODO: AUTOFIX add error handling -> \1 ', text)
            applied.append("CLOJURE.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix missing type hints
        if re.search(r'\(defn\s+\w+\s*\[', text):
            text = re.sub(r'(\(defn\s+\w+\s*\[)', r';; TODO: AUTOFIX add type hints\n\1', text)
            applied.append("CLOJURE.AUTOFIX.TYPE_HINTS_NOTE")
        
        # 7. Fix missing pre/post conditions
        if re.search(r'\(defn\s+\w+', text):
            text = re.sub(r'(\(defn\s+\w+)', r';; TODO: AUTOFIX add pre/post conditions\n\1', text)
            applied.append("CLOJURE.AUTOFIX.PRE_POST_CONDITIONS_NOTE")
        
        # 8. Fix missing namespace declaration
        if not re.search(r'\(ns\s+', text):
            text = '(ns my-namespace.core)\n' + text
            applied.append("CLOJURE.AUTOFIX.ADDED_NAMESPACE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = ClojureRepair()
