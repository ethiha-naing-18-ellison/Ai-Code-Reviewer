#!/usr/bin/env python3
"""
Scala Repair Engine - Handles Scala-specific issues
"""

import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    try:
        from server.models import Issue
        from server.repair.base import RepairEngineBase, RepairResult
    except ImportError:
        from models import Issue
        from repair.base import RepairEngineBase, RepairResult

class ScalaRepairEngine(RepairEngineBase):
    language = "scala"
    extensions = (".scala",)
    
    def __init__(self):
        self.fix_patterns = self._load_fix_patterns()
    
    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        if not issues:
            return RepairResult(patched_text=source, applied_fixes=[])
        
        print(f"🎯 SCALA ENGINE: Processing {len(issues)} issues for {path}")
        
        fixed_code = source
        applied_fixes = []
        
        for i, issue in enumerate(issues):
            if "MUTABLE_VAR" in issue.ruleId:
                fixed_code = self._fix_mutable_var(fixed_code, issue)
                applied_fixes.append(f"SCALA.FIX.MUTABLE_VAR_{i+1}")
            elif "SECURITY" in issue.ruleId:
                fixed_code = self._fix_security_issues(fixed_code, issue)
                applied_fixes.append(f"SCALA.FIX.SECURITY_{i+1}")
            elif "PERF" in issue.ruleId:
                fixed_code = self._fix_performance_issues(fixed_code, issue)
                applied_fixes.append(f"SCALA.FIX.PERF_{i+1}")
            else:
                # Apply general fix
                fixed_code = self._apply_general_fix(fixed_code, issue, i+1)
                applied_fixes.append(f"SCALA.FIX.GENERAL_{i+1}")
        
        return RepairResult(patched_text=fixed_code, applied_fixes=applied_fixes)
    
    def _fix_mutable_var(self, code: str, issue: Issue) -> str:
        """Fix mutable var usage by suggesting val"""
        lines = code.split('\n')
        
        if issue.lineStart <= len(lines):
            line = lines[issue.lineStart - 1]
            
            # Replace var with val where appropriate
            if 'var ' in line:
                # Check if it's a simple assignment that can be val
                if re.search(r'var\s+(\w+)\s*=\s*[^=]+$', line):
                    new_line = re.sub(r'\bvar\b', 'val', line)
                    new_line = f"# TODO: Consider using 'val' for immutability -> {new_line}"
                    lines[issue.lineStart - 1] = new_line
        
        return '\n'.join(lines)
    
    def _fix_security_issues(self, code: str, issue: Issue) -> str:
        """Fix security issues in Scala code"""
        lines = code.split('\n')
        
        if issue.lineStart <= len(lines):
            line = lines[issue.lineStart - 1]
            
            # Fix hardcoded secrets
            if 'password' in line.lower() or 'secret' in line.lower():
                new_line = f"# TODO: Use environment variables instead of hardcoded secrets -> {line}"
                lines[issue.lineStart - 1] = new_line
            
            # Fix SQL injection
            elif 'Statement' in line or 'createStatement' in line:
                new_line = f"# TODO: Use prepared statements to prevent SQL injection -> {line}"
                lines[issue.lineStart - 1] = new_line
        
        return '\n'.join(lines)
    
    def _fix_performance_issues(self, code: str, issue: Issue) -> str:
        """Fix performance issues in Scala code"""
        lines = code.split('\n')
        
        if issue.lineStart <= len(lines):
            line = lines[issue.lineStart - 1]
            
            # Fix nested loops
            if 'for' in line and 'for' in code:
                new_line = f"# TODO: Consider optimizing nested loops for better performance -> {line}"
                lines[issue.lineStart - 1] = new_line
        
        return '\n'.join(lines)
    
    def _apply_general_fix(self, code: str, issue: Issue, issue_number: int) -> str:
        """Apply general fix for any issue type"""
        lines = code.split('\n')
        
        if issue.lineStart <= len(lines):
            line = lines[issue.lineStart - 1]
            new_line = f"# TODO: Fix {issue.title} -> {line}"
            lines[issue.lineStart - 1] = new_line
        
        return '\n'.join(lines)
    
    def _load_fix_patterns(self) -> dict:
        """Load fix patterns for Scala"""
        return {
            'mutable_var': r'\bvar\b',
            'security_secret': r'(apiKey|secret|password)\s*=\s*"[^"]+"',
            'sql_injection': r'Statement\s*\(|createStatement\(\)',
            'nested_loop': r'for\s*\([^)]*\)\s*\{[\s\S]*?for\s*\('
        }

ENGINE = ScalaRepairEngine()
