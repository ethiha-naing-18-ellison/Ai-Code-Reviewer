#!/bin/bash
# Bash file with common issues

api_key="sk-1234567890abcdef" # Hardcoded secret

badMethod() {
    echo "Debug info" # echo in production
    
    # Unused variables
    unused_var="this is never used"
    another_unused="also never used"
    
    # Magic number
    if [ ${#unused_var} -gt 1000 ]; then
        echo "Large string"
    fi
    
    # Unquoted variables
    echo $unused_var
    
    # Command substitution without quotes
    result=$(ls -la)
    
    # Unquoted filenames
    ls file.txt
    cat data.txt
    grep pattern file.txt
    
    # Missing error handling
    rm important_file.txt
    cp source dest
    mv old new
}

# Unused function
unusedFunction() {
    echo "Never called"
}
