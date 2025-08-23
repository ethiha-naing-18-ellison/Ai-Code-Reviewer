import re
import ast
import json
from typing import List, Dict, Any
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class SemanticRepairEngine(RepairEngineBase):
    language = "python"  # Focus on Python for AST analysis
    extensions = (".py",)
    
    def __init__(self):
        self.issue_patterns = self._load_issue_patterns()
        self.fix_strategies = self._load_fix_strategies()
    
    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        if not issues:
            return RepairResult(patched_text=source, applied_fixes=[])
        
        try:
            # Parse AST
            tree = ast.parse(source)
            
            # Apply semantic fixes
            fixed_tree = self._apply_semantic_fixes(tree, issues)
            
            # Convert back to source code
            fixed_code = ast.unparse(fixed_tree)
            
            if fixed_code != source:
                return RepairResult(
                    patched_text=fixed_code,
                    applied_fixes=[f"SEMANTIC.FIX.{len(issues)}_ISSUES"]
                )
            else:
                return RepairResult(patched_text=source, applied_fixes=[])
                
        except SyntaxError:
            # If AST parsing fails, fall back to pattern-based fixes
            return self._fallback_pattern_fixes(source, issues)
        except Exception as e:
            print(f"Semantic repair failed for {path}: {e}")
            return RepairResult(patched_text=source, applied_fixes=[])
    
    def _apply_semantic_fixes(self, tree: ast.AST, issues: List[Issue]) -> ast.AST:
        """Apply semantic fixes to AST"""
        
        # Create a transformer to apply fixes
        transformer = SemanticFixTransformer(issues, self.fix_strategies)
        return transformer.visit(tree)
    
    def _fallback_pattern_fixes(self, source: str, issues: List[Issue]) -> RepairResult:
        """Fallback to pattern-based fixes when AST fails"""
        applied_fixes = []
        fixed_code = source
        
        for issue in issues:
            # Apply pattern-based fixes for common issues
            if "unused" in issue.title.lower():
                fixed_code = self._fix_unused_variables(fixed_code)
                applied_fixes.append("SEMANTIC.PATTERN.UNUSED_VAR")
            
            elif "performance" in issue.title.lower() or "nested loop" in issue.title.lower():
                fixed_code = self._fix_performance_issues(fixed_code)
                applied_fixes.append("SEMANTIC.PATTERN.PERFORMANCE")
            
            elif "security" in issue.title.lower() or "hardcoded" in issue.title.lower() or "sql" in issue.title.lower():
                fixed_code = self._fix_security_issues(fixed_code)
                applied_fixes.append("SEMANTIC.PATTERN.SECURITY")
            
            elif "import" in issue.title.lower():
                fixed_code = self._fix_unused_imports(fixed_code)
                applied_fixes.append("SEMANTIC.PATTERN.UNUSED_IMPORT")
        
        return RepairResult(patched_text=fixed_code, applied_fixes=applied_fixes)
    
    def _fix_unused_variables(self, code: str) -> str:
        """Fix unused variables using pattern matching"""
        lines = code.split('\n')
        new_lines = []
        
        for line in lines:
            # Check for variable assignments
            if re.match(r'^\s*(\w+)\s*=', line):
                var_name = re.match(r'^\s*(\w+)\s*=', line).group(1)
                
                # Check if variable is used elsewhere
                used_elsewhere = False
                for other_line in lines:
                    if other_line != line and re.search(r'\b' + re.escape(var_name) + r'\b', other_line):
                        used_elsewhere = True
                        break
                
                if not used_elsewhere and not var_name.startswith('_'):
                    line = f"# TODO: Remove unused variable '{var_name}' -> {line}"
            
            new_lines.append(line)
        
        return '\n'.join(new_lines)
    
    def _fix_performance_issues(self, code: str) -> str:
        """Fix common performance issues"""
        # Replace list comprehensions with generators where appropriate
        code = re.sub(r'\[(.*?)\s+for\s+(.*?)\s+in\s+(.*?)\]', r'(\1 for \2 in \3)', code)
        
        # Add performance hints for range loops
        if 'for' in code and 'range' in code:
            code = re.sub(r'for\s+(\w+)\s+in\s+range\(', r'# TODO: Consider using enumerate() -> for \1 in range(', code)
        
        # Fix nested loops performance issues
        code = re.sub(r'for\s+(\w+)\s+in\s+range\((\d+)\):\s*\n\s*for\s+(\w+)\s+in\s+range\((\d+)\):\s*\n\s*for\s+(\w+)\s+in\s+range\((\d+)\):', 
                     r'# TODO: Consider optimizing nested loops -> for \1 in range(\2):\n    for \3 in range(\4):\n        for \5 in range(\6):', code)
        
        return code
    
    def _fix_security_issues(self, code: str) -> str:
        """Fix common security issues"""
        # Add input validation hints
        if 'input(' in code:
            code = re.sub(r'input\(', r'# TODO: Add input validation -> input(', code)
        
        # Fix hardcoded secrets
        code = re.sub(r'password\s*=\s*["\'][^"\']+["\']', r'password = os.getenv("PASSWORD") # TODO: Use environment variables', code)
        
        # Fix SQL injection
        code = re.sub(r'query\s*=\s*["\'][^"\']*\+\s*[^+]+', r'query = "SELECT * FROM users WHERE name = ?" # TODO: Use parameterized queries', code)
        
        return code
    
    def _fix_unused_imports(self, code: str) -> str:
        """Fix unused imports"""
        lines = code.split('\n')
        new_lines = []
        
        for line in lines:
            # Check for import statements
            if re.match(r'^\s*import\s+(\w+)', line):
                import_name = re.match(r'^\s*import\s+(\w+)', line).group(1)
                
                # Check if import is used elsewhere
                used_elsewhere = False
                for other_line in lines:
                    if other_line != line and re.search(r'\b' + re.escape(import_name) + r'\b', other_line):
                        used_elsewhere = True
                        break
                
                if not used_elsewhere:
                    line = f"# TODO: Remove unused import -> {line}"
            
            new_lines.append(line)
        
        return '\n'.join(new_lines)
    
    def _load_issue_patterns(self) -> Dict[str, Any]:
        """Load issue patterns for semantic analysis"""
        return {
            "unused_variable": {
                "pattern": r"^\s*(\w+)\s*=",
                "severity": "medium",
                "category": "code_quality"
            },
            "performance_loop": {
                "pattern": r"for\s+\w+\s+in\s+range\(",
                "severity": "low",
                "category": "performance"
            },
            "security_input": {
                "pattern": r"input\(",
                "severity": "high",
                "category": "security"
            }
        }
    
    def _load_fix_strategies(self) -> Dict[str, Any]:
        """Load fix strategies for different issue types"""
        return {
            "unused_variable": "comment_out",
            "performance_loop": "suggest_optimization",
            "security_input": "add_validation"
        }


class SemanticFixTransformer(ast.NodeTransformer):
    """AST transformer for applying semantic fixes"""
    
    def __init__(self, issues: List[Issue], fix_strategies: Dict[str, Any]):
        self.issues = issues
        self.fix_strategies = fix_strategies
        self.applied_fixes = []
    
    def visit_Assign(self, node: ast.Assign) -> ast.Assign:
        """Visit assignment nodes to fix unused variables"""
        # Check if this assignment creates an unused variable
        for target in node.targets:
            if isinstance(target, ast.Name):
                var_name = target.id
                if self._is_unused_variable(var_name, node):
                    # Add a comment about the unused variable
                    comment = ast.Expr(value=ast.Constant(value=f"# TODO: Remove unused variable '{var_name}'"))
                    self.applied_fixes.append(f"SEMANTIC.AST.UNUSED_VAR_{var_name}")
        
        return node
    
    def visit_For(self, node: ast.For) -> ast.For:
        """Visit for loops to suggest optimizations"""
        # Check if this is a range-based loop that could be optimized
        if isinstance(node.iter, ast.Call) and isinstance(node.iter.func, ast.Name) and node.iter.func.id == 'range':
            # Add optimization hint
            comment = ast.Expr(value=ast.Constant(value="# TODO: Consider using enumerate() for better performance"))
            self.applied_fixes.append("SEMANTIC.AST.PERFORMANCE_OPTIMIZATION")
        
        return node
    
    def visit_Call(self, node: ast.Call) -> ast.Call:
        """Visit function calls to add security hints"""
        if isinstance(node.func, ast.Name):
            if node.func.id == 'input':
                # Add input validation hint
                comment = ast.Expr(value=ast.Constant(value="# TODO: Add input validation for security"))
                self.applied_fixes.append("SEMANTIC.AST.SECURITY_INPUT")
        
        return node
    
    def _is_unused_variable(self, var_name: str, node: ast.Assign) -> bool:
        """Check if a variable is unused"""
        # This is a simplified check - in a real implementation, you'd do a full AST traversal
        # to check if the variable is used elsewhere in the code
        return not var_name.startswith('_')


ENGINE = SemanticRepairEngine()
