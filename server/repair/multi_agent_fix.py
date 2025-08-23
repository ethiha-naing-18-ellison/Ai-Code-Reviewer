import re
import json
from typing import List, Dict, Any
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class SecurityAgent:
    """Specialized agent for security-related issues"""
    
    def fix(self, code: str, issues: List[Issue]) -> str:
        fixed_code = code
        
        for issue in issues:
            if "security" in issue.title.lower() or "vulnerability" in issue.title.lower():
                fixed_code = self._apply_security_fixes(fixed_code, issue)
        
        return fixed_code
    
    def _apply_security_fixes(self, code: str, issue: Issue) -> str:
        """Apply security-specific fixes"""
        
        # SQL Injection fixes
        if "sql" in issue.title.lower() and "injection" in issue.title.lower():
            code = re.sub(r'execute\s*\(\s*[\'"`]([^\'"`]*)\s*\+\s*', r'# TODO: Use parameterized queries -> execute(', code)
        
        # Input validation fixes
        if "input" in issue.title.lower() and "validation" in issue.title.lower():
            code = re.sub(r'input\s*\(', r'# TODO: Add input validation -> input(', code)
        
        # Hardcoded secrets
        if "secret" in issue.title.lower() or "password" in issue.title.lower():
            code = re.sub(r'password\s*=\s*[\'"`][^\'"`]+[\'"`]', r'password = os.getenv("PASSWORD") # TODO: Use environment variables', code)
        
        # XSS prevention
        if "xss" in issue.title.lower() or "cross-site" in issue.title.lower():
            code = re.sub(r'\.innerHTML\s*=', r'.textContent = # TODO: Use textContent to prevent XSS', code)
        
        return code

class PerformanceAgent:
    """Specialized agent for performance-related issues"""
    
    def fix(self, code: str, issues: List[Issue]) -> str:
        fixed_code = code
        
        for issue in issues:
            if "performance" in issue.title.lower() or "slow" in issue.title.lower():
                fixed_code = self._apply_performance_fixes(fixed_code, issue)
        
        return fixed_code
    
    def _apply_performance_fixes(self, code: str, issue: Issue) -> str:
        """Apply performance-specific fixes"""
        
        # Loop optimizations
        if "loop" in issue.title.lower():
            # Replace range loops with enumerate where appropriate
            code = re.sub(r'for\s+(\w+)\s+in\s+range\s*\(\s*len\s*\(([^)]+)\)\s*\):', 
                         r'for \1, item in enumerate(\2):', code)
        
        # List comprehension optimizations
        if "comprehension" in issue.title.lower():
            # Convert list comprehensions to generators for large datasets
            code = re.sub(r'\[(.*?)\s+for\s+(.*?)\s+in\s+(.*?)\]', 
                         r'(\1 for \2 in \3) # TODO: Consider generator for large datasets', code)
        
        # Database query optimizations
        if "query" in issue.title.lower() and "slow" in issue.title.lower():
            code = re.sub(r'SELECT\s+\*', r'SELECT specific_columns # TODO: Select only needed columns', code)
        
        return code

class StyleAgent:
    """Specialized agent for code style and quality issues"""
    
    def fix(self, code: str, issues: List[Issue]) -> str:
        fixed_code = code
        
        for issue in issues:
            if "style" in issue.title.lower() or "quality" in issue.title.lower():
                fixed_code = self._apply_style_fixes(fixed_code, issue)
        
        return fixed_code
    
    def _apply_style_fixes(self, code: str, issue: Issue) -> str:
        """Apply style-specific fixes"""
        
        # Variable naming
        if "naming" in issue.title.lower():
            code = re.sub(r'\b([a-z])\w*\s*=', r'# TODO: Use descriptive variable names -> \1 =', code)
        
        # Function length
        if "function" in issue.title.lower() and "long" in issue.title.lower():
            code = re.sub(r'def\s+(\w+)\s*\(', r'# TODO: Consider breaking into smaller functions -> def \1(', code)
        
        # Magic numbers
        if "magic" in issue.title.lower() and "number" in issue.title.lower():
            code = re.sub(r'\b(\d{3,})\b', r'# TODO: Define constant for magic number \1', code)
        
        return code

class LogicAgent:
    """Specialized agent for logic and algorithm issues"""
    
    def fix(self, code: str, issues: List[Issue]) -> str:
        fixed_code = code
        
        for issue in issues:
            if "logic" in issue.title.lower() or "algorithm" in issue.title.lower():
                fixed_code = self._apply_logic_fixes(fixed_code, issue)
        
        return fixed_code
    
    def _apply_logic_fixes(self, code: str, issue: Issue) -> str:
        """Apply logic-specific fixes"""
        
        # Null pointer checks
        if "null" in issue.title.lower() or "none" in issue.title.lower():
            code = re.sub(r'(\w+)\.(\w+)\s*\(', r'# TODO: Add null check -> \1.\2(', code)
        
        # Error handling
        if "error" in issue.title.lower() and "handling" in issue.title.lower():
            code = re.sub(r'(\w+)\s*\([^)]*\)', r'# TODO: Add try-catch error handling -> \1(...)', code)
        
        # Algorithm improvements
        if "algorithm" in issue.title.lower():
            code = re.sub(r'for\s+(\w+)\s+in\s+(\w+):', r'# TODO: Consider more efficient algorithm -> for \1 in \2:', code)
        
        return code

class RefactorAgent:
    """Specialized agent for refactoring suggestions"""
    
    def fix(self, code: str, issues: List[Issue]) -> str:
        fixed_code = code
        
        for issue in issues:
            if "refactor" in issue.title.lower() or "duplicate" in issue.title.lower():
                fixed_code = self._apply_refactor_fixes(fixed_code, issue)
        
        return fixed_code
    
    def _apply_refactor_fixes(self, code: str, issue: Issue) -> str:
        """Apply refactoring-specific fixes"""
        
        # Extract method suggestions
        if "extract" in issue.title.lower() and "method" in issue.title.lower():
            code = re.sub(r'def\s+(\w+)\s*\([^)]*\):', r'# TODO: Consider extracting common functionality -> def \1(...):', code)
        
        # Remove duplication
        if "duplicate" in issue.title.lower():
            code = re.sub(r'(\w+)\s*=\s*([^;]+);\s*\1\s*=\s*\2', r'# TODO: Remove duplicate assignment -> \1 = \2', code)
        
        # Simplify conditions
        if "condition" in issue.title.lower() and "complex" in issue.title.lower():
            code = re.sub(r'if\s+([^:]+):', r'# TODO: Simplify complex condition -> if \1:', code)
        
        return code

class MultiAgentRepairEngine(RepairEngineBase):
    """Multi-agent repair system that coordinates specialized agents"""
    
    language = "generic"
    extensions = ("*",)  # Works with all file types
    
    def __init__(self):
        self.agents = {
            'security': SecurityAgent(),
            'performance': PerformanceAgent(),
            'style': StyleAgent(),
            'logic': LogicAgent(),
            'refactor': RefactorAgent()
        }
    
    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        if not issues:
            return RepairResult(patched_text=source, applied_fixes=[])
        
        try:
            # Group issues by type
            issue_groups = self._group_issues_by_type(issues)
            
            # Apply fixes using specialized agents
            fixed_code = source
            applied_fixes = []
            
            for agent_type, agent_issues in issue_groups.items():
                if agent_type in self.agents:
                    agent = self.agents[agent_type]
                    fixed_code = agent.fix(fixed_code, agent_issues)
                    applied_fixes.append(f"MULTI_AGENT.{agent_type.upper()}.FIX")
            
            if fixed_code != source:
                return RepairResult(patched_text=fixed_code, applied_fixes=applied_fixes)
            else:
                return RepairResult(patched_text=source, applied_fixes=[])
                
        except Exception as e:
            print(f"Multi-agent repair failed for {path}: {e}")
            return RepairResult(patched_text=source, applied_fixes=[])
    
    def _group_issues_by_type(self, issues: List[Issue]) -> Dict[str, List[Issue]]:
        """Group issues by their type for specialized agent handling"""
        issue_groups = {
            'security': [],
            'performance': [],
            'style': [],
            'logic': [],
            'refactor': []
        }
        
        for issue in issues:
            description = issue.title.lower()
            
            # Categorize issues based on keywords
            if any(keyword in description for keyword in ['security', 'vulnerability', 'injection', 'xss', 'secret']):
                issue_groups['security'].append(issue)
            elif any(keyword in description for keyword in ['performance', 'slow', 'optimization', 'efficiency']):
                issue_groups['performance'].append(issue)
            elif any(keyword in description for keyword in ['style', 'quality', 'naming', 'format']):
                issue_groups['style'].append(issue)
            elif any(keyword in description for keyword in ['logic', 'algorithm', 'null', 'error']):
                issue_groups['logic'].append(issue)
            elif any(keyword in description for keyword in ['refactor', 'duplicate', 'extract', 'simplify']):
                issue_groups['refactor'].append(issue)
            else:
                # Default to style for uncategorized issues
                issue_groups['style'].append(issue)
        
        # Remove empty groups
        return {k: v for k, v in issue_groups.items() if v}

ENGINE = MultiAgentRepairEngine()
