import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class FsharpRepair(RepairEngineBase):
    language = "fsharp"
    extensions = (".fs", ".fsi", ".fsx")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix printfn/printf statements (comment them out)
        if re.search(r'\b(printfn|printf)\s+', text):
            text = re.sub(r'\b(printfn|printf)\s+', r'// AUTOFIX: \1 ', text)
            applied.append("FSHARP.AUTOFIX.PRINTFN_PRINTF_COMMENTED")
        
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
                        line = f"// AUTOFIX: unused variable -> {line}"
                        applied.append("FSHARP.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'(* TODO: AUTOFIX magic number \1 *)', text)
            applied.append("FSHARP.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix mutable variables
        if re.search(r'\bmutable\s+', text):
            text = re.sub(r'\bmutable\s+', r'(* TODO: AUTOFIX consider immutable -> mutable *) ', text)
            applied.append("FSHARP.AUTOFIX.MUTABLE_VAR_NOTE")
        
        # 5. Fix missing type annotations
        if re.search(r'let\s+\w+\s*=', text):
            text = re.sub(r'(let\s+\w+\s*=)', r'(* TODO: AUTOFIX add type annotation *) \1', text)
            applied.append("FSHARP.AUTOFIX.TYPE_ANNOTATION_NOTE")
        
        # 6. Fix unsafe functions
        if re.search(r'\b(unbox|box)\s*\(', text):
            text = re.sub(r'\b(unbox|box)\s*\(', r'(* TODO: AUTOFIX unsafe function -> \1(*)', text)
            applied.append("FSHARP.AUTOFIX.UNSAFE_FUNCTION_NOTE")
        
        # 7. Fix missing error handling
        if re.search(r'\b(File\.ReadAllText|File\.WriteAllText)\s*\(', text):
            text = re.sub(r'\b(File\.ReadAllText|File\.WriteAllText)\s*\(', r'(* TODO: AUTOFIX add error handling -> \1(*)', text)
            applied.append("FSHARP.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 8. Fix missing open statements
        if re.search(r'\b(List|Array|Seq)\s*\.', text):
            text = re.sub(r'\b(List|Array|Seq)\s*\.', r'(* TODO: AUTOFIX consider opening module *) \1.', text)
            applied.append("FSHARP.AUTOFIX.MODULE_OPEN_NOTE")
        
        # 9. Fix missing |> operator
        if re.search(r'\(\s*\w+\s+\w+', text):
            text = re.sub(r'\(\s*(\w+)\s+(\w+)', r'(* TODO: AUTOFIX consider |> operator *) (\1 \2', text)
            applied.append("FSHARP.AUTOFIX.PIPELINE_OPERATOR_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = FsharpRepair()
