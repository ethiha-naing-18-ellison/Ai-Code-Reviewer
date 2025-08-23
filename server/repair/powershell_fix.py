import re
from typing import List
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class PowerShellRepair(RepairEngineBase):
    language = "powershell"
    extensions = (".ps1", ".psm1")

    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        applied = []
        text = source
        
        # 1. Fix Write-Host statements (comment them out)
        if re.search(r'\bWrite-Host\s+', text):
            text = re.sub(r'\bWrite-Host\s+', r'# AUTOFIX: Write-Host ', text)
            applied.append("POWERSHELL.AUTOFIX.WRITE_HOST_COMMENTED")
        
        # 2. Fix unused variables
        lines = text.split('\n')
        new_lines = []
        for line in lines:
            # Check for variable declarations
            if re.match(r'\s*\$(\w+)\s*=', line):
                var_match = re.match(r'\s*\$(\w+)\s*=', line)
                if var_match:
                    var_name = var_match.group(1)
                    # Check if this variable is used elsewhere
                    used_elsewhere = False
                    for other_line in lines:
                        if other_line != line and re.search(r'\$' + re.escape(var_name) + r'\b', other_line):
                            used_elsewhere = True
                            break
                    if not used_elsewhere and not var_name.startswith('_'):
                        line = f"# AUTOFIX: unused variable -> {line}"
                        applied.append("POWERSHELL.AUTOFIX.UNUSED_VAR_COMMENTED")
            new_lines.append(line)
        text = '\n'.join(new_lines)
        
        # 3. Fix magic numbers
        if re.search(r'\b\d{3,}\b', text):
            text = re.sub(r'\b(\d{3,})\b', r'# TODO: AUTOFIX magic number \1', text)
            applied.append("POWERSHELL.AUTOFIX.MAGIC_NUMBER_NOTE")
        
        # 4. Fix unquoted strings
        if re.search(r'\b(Get-Content|Set-Content|Out-File)\s+[^"\s]', text):
            text = re.sub(r'\b(Get-Content|Set-Content|Out-File)\s+([^"\s]+)', r'\1 "\2"', text)
            applied.append("POWERSHELL.AUTOFIX.QUOTED_STRINGS")
        
        # 5. Fix missing error handling
        if re.search(r'\b(Remove-Item|Copy-Item|Move-Item)\s+', text):
            text = re.sub(r'\b(Remove-Item|Copy-Item|Move-Item)\s+', r'# TODO: AUTOFIX add error handling -> \1 ', text)
            applied.append("POWERSHELL.AUTOFIX.ERROR_HANDLING_NOTE")
        
        # 6. Fix pipeline without error handling
        if re.search(r'\|\s*', text):
            text = re.sub(r'\|\s*', r' | # TODO: AUTOFIX add error handling', text)
            applied.append("POWERSHELL.AUTOFIX.PIPELINE_ERROR_HANDLING")
        
        # 7. Fix unquoted parameters
        if re.search(r'\b(Get-Process|Stop-Process|Start-Process)\s+[^"\s]', text):
            text = re.sub(r'\b(Get-Process|Stop-Process|Start-Process)\s+([^"\s]+)', r'\1 "\2"', text)
            applied.append("POWERSHELL.AUTOFIX.QUOTED_PARAMETERS")
        
        # 8. Fix missing strict mode
        if not re.search(r'Set-StrictMode', text):
            text = 'Set-StrictMode -Version Latest\n' + text
            applied.append("POWERSHELL.AUTOFIX.ADDED_STRICT_MODE")
        
        # 9. Fix unquoted paths
        if re.search(r'\b(Test-Path|New-Item|Remove-Item)\s+[^"\s]', text):
            text = re.sub(r'\b(Test-Path|New-Item|Remove-Item)\s+([^"\s]+)', r'\1 "\2"', text)
            applied.append("POWERSHELL.AUTOFIX.QUOTED_PATHS")
        
        return RepairResult(patched_text=text, applied_fixes=applied)

ENGINE = PowerShellRepair()
