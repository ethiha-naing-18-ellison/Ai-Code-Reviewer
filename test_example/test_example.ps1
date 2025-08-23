# PowerShell file with common issues

$api_key = "sk-1234567890abcdef" # Hardcoded secret

function BadMethod {
    Write-Host "Debug info" # Write-Host in production
    
    # Unused variables
    $unused_var = "this is never used"
    $another_unused = "also never used"
    
    # Magic number
    if ($unused_var.Length -gt 1000) {
        Write-Host "Large string"
    }
    
    # Unquoted strings
    Get-Content file.txt
    Set-Content output.txt "data"
    Out-File result.txt "content"
    
    # Missing error handling
    Remove-Item important_file.txt
    Copy-Item source dest
    Move-Item old new
    
    # Pipeline without error handling
    Get-Process | Where-Object {$_.CPU -gt 1000}
    
    # Unquoted parameters
    Get-Process notepad
    Stop-Process chrome
    Start-Process calc
    
    # Unquoted paths
    Test-Path file.txt
    New-Item directory
    Remove-Item file.txt
}

# Unused function
function UnusedFunction {
    Write-Host "Never called"
}
