import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class SqlRepair(RepairEngineBase):
    language = "sql"
    extensions = (".sql",)

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix SELECT * (comment them out)
        if re.search(r'\bSELECT\s+\*\s+FROM', text, re.IGNORECASE):
            text = re.sub(r'\bSELECT\s+\*\s+FROM', r'-- AUTOFIX: SELECT * FROM', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.SELECT_STAR_COMMENTED")
        
        # 2. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'-- TODO: AUTOFIX magic number \1', text)
            applied.append("SQL.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 3. Fix string concatenation
        if re.search(r'\|\|', text):
            text = re.sub(r'\|\|', r'|| -- TODO: AUTOFIX consider CONCAT()', text)
            applied.append("SQL.AUTOFIX.STRING_CONCAT_NOTE")
        
        # 4. Fix missing LIMIT
        if re.search(r'\bSELECT\s+.*\bFROM\s+.*(?!\bLIMIT\b)', text, re.IGNORECASE):
            text = re.sub(r'(\bSELECT\s+.*\bFROM\s+.*?)(;|$)', r'\1 -- TODO: AUTOFIX add LIMIT\2', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.MISSING_LIMIT_NOTE")
        
        # 5. Fix unquoted identifiers
        if re.search(r'\b(INSERT|UPDATE|DELETE)\s+INTO\s+(\w+)', text, re.IGNORECASE):
            text = re.sub(r'\b(INSERT|UPDATE|DELETE)\s+INTO\s+(\w+)', r'\1 INTO "\2"', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.QUOTED_IDENTIFIERS")
        
        # 6. Fix missing WHERE in DELETE/UPDATE
        if re.search(r'\b(DELETE|UPDATE)\s+.*(?!\bWHERE\b)', text, re.IGNORECASE):
            text = re.sub(r'(\b(DELETE|UPDATE)\s+.*?)(;|$)', r'\1 -- TODO: AUTOFIX add WHERE clause\3', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.MISSING_WHERE_NOTE")
        
        # 7. Fix unquoted string literals
        if re.search(r'=\s*[^"\']\w+[^"\']', text):
            text = re.sub(r'=\s*([^"\']\w+[^"\'])', r'= "\1"', text)
            applied.append("SQL.AUTOFIX.QUOTED_STRING_LITERALS")
        
        # 8. Fix missing ORDER BY
        if re.search(r'\bSELECT\s+.*\bFROM\s+.*(?!\bORDER\s+BY\b)', text, re.IGNORECASE):
            text = re.sub(r'(\bSELECT\s+.*\bFROM\s+.*?)(;|$)', r'\1 -- TODO: AUTOFIX consider ORDER BY\2', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.MISSING_ORDER_BY_NOTE")
        
        # 9. Fix missing indexes hint
        if re.search(r'\bJOIN\s+', text, re.IGNORECASE):
            text = re.sub(r'\b(JOIN\s+)', r'\1-- TODO: AUTOFIX consider indexes ', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.INDEX_HINT_NOTE")
        
        # 10. Fix missing transaction control
        if re.search(r'\b(INSERT|UPDATE|DELETE)\s+', text, re.IGNORECASE):
            text = re.sub(r'(\b(INSERT|UPDATE|DELETE)\s+)', r'-- TODO: AUTOFIX consider transaction control\n\1', text, flags=re.IGNORECASE)
            applied.append("SQL.AUTOFIX.TRANSACTION_CONTROL_NOTE")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = SqlRepair()
