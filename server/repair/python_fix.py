import ast, re
from typing import List, Tuple
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
    from ..utils.diff import unified_diff
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult
    from utils.diff import unified_diff

class MutableDefaultFixer(ast.NodeTransformer):
    applied = False
    def visit_FunctionDef(self, node: ast.FunctionDef):
        changed = False
        new_defaults = []
        for d in node.args.defaults:
            if isinstance(d, (ast.List, ast.Set, ast.Dict)):
                new_defaults.append(ast.Constant(value=None))
                changed = True
            else:
                new_defaults.append(d)
        if changed:
            # Insert guard: if param is None -> init literal
            init_lines = []
            for i, d in enumerate(node.args.defaults):
                if isinstance(d, ast.List):
                    name = node.args.args[len(node.args.args)-len(node.args.defaults)+i].arg
                    init_lines.append(ast.parse(f"if {name} is None:\n    {name} = []").body[0])
                elif isinstance(d, ast.Set):
                    name = node.args.args[len(node.args.args)-len(node.args.defaults)+i].arg
                    init_lines.append(ast.parse(f"if {name} is None:\n    {name} = set()").body[0])
                elif isinstance(d, ast.Dict):
                    name = node.args.args[len(node.args.args)-len(node.args.defaults)+i].arg
                    init_lines.append(ast.parse(f"if {name} is None:\n    {name} = {{}}").body[0])
            node.args.defaults = new_defaults
            node.body = init_lines + node.body
            MutableDefaultFixer.applied = True
        return self.generic_visit(node)

class BroadExceptFixer(ast.NodeTransformer):
    applied = False
    def visit_ExceptHandler(self, node: ast.ExceptHandler):
        # Bare except -> except Exception as e
        if node.type is None:
            BroadExceptFixer.applied = True
            node.type = ast.Name(id="Exception")
            node.name = node.name or "e"
        return self.generic_visit(node)

class UnreachableFixer(ast.NodeTransformer):
    applied = False
    def visit_FunctionDef(self, node: ast.FunctionDef):
        new_body = []
        reachable = True
        for stmt in node.body:
            new_body.append(stmt)
            if isinstance(stmt, (ast.Return, ast.Raise)):
                reachable = False
            elif not reachable:
                # remove unreachable statements
                UnreachableFixer.applied = True
                new_body.pop()  # drop this stmt
        node.body = new_body
        return self.generic_visit(node)

def _remove_unused_imports(src: str, issues: List[Issue]) -> Tuple[str, bool]:
    removed = False
    lines = src.splitlines()
    # simple heuristic: comment out unused import lines flagged by ruleId contains "UNUSED_IMPORT"
    unused_lines = set([i.lineStart for i in issues if i.ruleId.endswith("UNUSED_IMPORT") or "UNUSED_IMPORT" in i.ruleId])
    for ln in sorted(unused_lines):
        if 1 <= ln <= len(lines) and lines[ln-1].lstrip().startswith(("import","from ")):
            lines[ln-1] = "# AUTOFIX: removed unused import -> " + lines[ln-1]
            removed = True
    return "\n".join(lines), removed

def _replace_md5(src: str) -> Tuple[str, bool]:
    # naive: hashlib.md5( -> hashlib.sha256(
    pat = re.compile(r"\bhashlib\.md5\s*\(")
    new, n = pat.subn("hashlib.sha256(", src)
    return new, n > 0

def _wrap_eval_exec(src: str) -> Tuple[str, bool]:
    changed = False
    # eval(expr) -> literal_eval(expr) if we import ast.literal_eval (inject import if missing)
    if re.search(r"\beval\s*\(", src):
        changed = True
        if "from ast import literal_eval" not in src and "ast.literal_eval" not in src:
            src = "from ast import literal_eval  # AUTOFIX\n" + src
        src = re.sub(r"\beval\s*\(", "literal_eval(", src)
    # exec(cmd) -> # AUTOFIX: dangerous exec removed; raise or comment
    if re.search(r"\bexec\s*\(", src):
        changed = True
        src = re.sub(r"\bexec\s*\(", "# AUTOFIX removed exec(  # REVIEW ", src)
    return src, changed

class PythonRepairEngine(RepairEngineBase):
    language = "python"
    extensions = (".py",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied: List[str] = []
        # 1) Unused imports (textual)
        src1, did = _remove_unused_imports(source, issues)
        if did: applied.append("PY.AUTOFIX.UNUSED_IMPORTS")

        # 2) AST passes
        try:
            tree = ast.parse(src1)
        except SyntaxError:
            # Can't AST-transform broken code; return textual fixes only
            return RepairResult(patched_text=src1, applied_fixes=applied)

        fixers = [MutableDefaultFixer(), BroadExceptFixer(), UnreachableFixer()]
        for f in fixers: f.visit(tree)
        changed = any([getattr(MutableDefaultFixer, "applied", False),
                       getattr(BroadExceptFixer, "applied", False),
                       getattr(UnreachableFixer, "applied", False)])
        if changed:
            src2 = ast.unparse(tree)
            if MutableDefaultFixer.applied: applied.append("PY.AUTOFIX.MUTABLE_DEFAULT")
            if BroadExceptFixer.applied: applied.append("PY.AUTOFIX.BROAD_EXCEPT_TO_EXCEPTION")
            if UnreachableFixer.applied: applied.append("PY.AUTOFIX.UNREACHABLE_REMOVED")
        else:
            src2 = src1

        # 3) Textual safety rewrites
        src3, did_md5 = _replace_md5(src2)
        if did_md5: applied.append("PY.AUTOFIX.MD5_TO_SHA256")
        src4, did_eval = _wrap_eval_exec(src3)
        if did_eval: applied.append("PY.AUTOFIX.EVAL_EXEC_WRAPPED")

        return RepairResult(patched_text=src4, applied_fixes=applied)

ENGINE = PythonRepairEngine()
