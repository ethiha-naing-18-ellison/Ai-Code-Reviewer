import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class OcamlRepair(RepairEngineBase):
    language = "ocaml"
    extensions = (".ml", ".mli")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix print statements (comment them out)
        if re.search(r'\b(print_string|print_endline|Printf\.printf)\s*\(', text):
            text = re.sub(r'\b(print_string|print_endline|Printf\.printf)\s*\(', r'(* AUTOFIX: \1(', text)
            applied.append("OCAML.AUTOFIX.PRINT_COMMENTED")
        
        # 2. Fix unused variables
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
                        if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"(* AUTOFIX: unused variable -> {line} *)"
                        applied.append("OCAML.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'(* TODO: AUTOFIX magic number \1 *)', text)
            applied.append("OCAML.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix mutable variables
        if re.search(r'\bref\s+', text):
            text = re.sub(r'\bref\s+', r'(* TODO: AUTOFIX consider immutable -> ref *) ', text)
            applied.append("OCAML.AUTOFIX.MUTABLE_REF_NOTE")
        
        # 5. Fix missing type annotations
        if re.search(r'let\s+\w+\s*=', text):
            text = re.sub(r'(let\s+\w+\s*=)', r'(* TODO: AUTOFIX add type annotation *) \1', text)
            applied.append("OCAML.AUTOFIX.TYPE_ANNOTATION_NOTE")
        
        # 6. Fix unsafe functions
        if re.search(r'\b(Obj\.magic|unsafe_string)\s*\(', text):
            text = re.sub(r'\b(Obj\.magic|unsafe_string)\s*\(', r'(* TODO: AUTOFIX unsafe function -> \1(*)', text)
            applied.append("OCAML.AUTOFIX.UNSAFE_FUNCTION_NOTE")
        
        # 7. Fix missing error handling
        if re.search(r'\b(open_in|open_out)\s*\(', text):
            text = re.sub(r'\b(open_in|open_out)\s*\(', r'(* TODO: AUTOFIX add error handling -> \1(*)', text)
            applied.append("OCAML.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 8. Fix missing module opens
        if re.search(r'\b(List|Array|String)\s*\.', text):
            text = re.sub(r'\b(List|Array|String)\s*\.', r'(* TODO: AUTOFIX consider opening module *) \1.', text)
            applied.append("OCAML.AUTOFIX.MODULE_OPEN_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = OcamlRepair()
