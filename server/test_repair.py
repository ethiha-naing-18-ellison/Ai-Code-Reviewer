#!/usr/bin/env python3
"""
Test script to verify repair engines are working correctly
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from repair.registry import get_repair_engines
from models import Issue

def test_python_repair():
    """Test Python repair engine"""
    print("Testing Python repair engine...")
    
    # Original problematic code
    original_code = '''import hashlib
import os  # unused import

def bad_function(items=[]):  # mutable default
    """Function with mutable default argument"""
    items.append("bad")
    return items

def broad_except():
    """Function with bare except"""
    try:
        x = 1 / 0
    except:  # bare except
        print("Error")

def unreachable_code():
    """Function with unreachable code"""
    return "done"
    print("This will never execute")  # unreachable

def use_md5():
    """Function using weak MD5"""
    return hashlib.md5("password".encode()).hexdigest()

def use_eval():
    """Function using eval"""
    return eval("2 + 2")

def use_exec():
    """Function using exec"""
    exec("print('Hello')")
'''
    
    # Mock issues that would be detected
    mock_issues = [
        Issue(
            id="1",
            ruleId="PY.UNUSED_IMPORT",
            title="Unused import",
            severity="warning",
            filePath="test.py",
            lineStart=2,
            lineEnd=2,
            confidence=0.9,
            tags=["python", "unused"],
            explanation="Import 'os' is not used",
            suggestion="Remove the unused import"
        ),
        Issue(
            id="2", 
            ruleId="PY.MUTABLE_DEFAULT",
            title="Mutable default argument",
            severity="warning",
            filePath="test.py",
            lineStart=4,
            lineEnd=4,
            confidence=0.9,
            tags=["python", "mutable"],
            explanation="Using mutable default argument",
            suggestion="Use None as default and initialize inside function"
        )
    ]
    
    # Get repair engines
    engines = get_repair_engines()
    print(f"Found {len(engines)} repair engines")
    
    # Find Python engine
    python_engine = None
    for engine in engines:
        if engine.language == "python":
            python_engine = engine
            break
    
    if not python_engine:
        print("❌ Python repair engine not found!")
        return False
    
    print("✅ Python repair engine found")
    
    # Apply repair
    result = python_engine.repair("test.py", original_code, mock_issues)
    
    print(f"Applied fixes: {result.applied_fixes}")
    print(f"Number of fixes applied: {len(result.applied_fixes)}")
    
    if len(result.applied_fixes) == 0:
        print("❌ No fixes were applied!")
        return False
    
    print("\n=== ORIGINAL CODE ===")
    print(original_code)
    
    print("\n=== REPAIRED CODE ===")
    print(result.patched_text)
    
    # Check if specific fixes were applied
    repaired_code = result.patched_text
    
    checks = [
        ("MD5 replaced with SHA256", "hashlib.sha256(" in repaired_code),
        ("eval replaced with literal_eval", "literal_eval(" in repaired_code),
        ("exec commented out", "# AUTOFIX removed exec(" in repaired_code),
        ("Bare except fixed", "except Exception" in repaired_code),
        ("Mutable default fixed", "if items is None:" in repaired_code),
    ]
    
    print("\n=== FIX VERIFICATION ===")
    all_passed = True
    for check_name, passed in checks:
        status = "✅" if passed else "❌"
        print(f"{status} {check_name}: {passed}")
        if not passed:
            all_passed = False
    
    return all_passed

def test_generic_repair():
    """Test generic repair engine"""
    print("\nTesting generic repair engine...")
    
    # Original problematic code
    original_code = '''// Test file for generic pattern repairs

// Insecure HTTP URL
const apiUrl = "http://api.example.com/data";

// Hardcoded secret
const apiKey = "sk-1234567890abcdef";

// SQL concatenation (should be commented)
const query = "SELECT * FROM users WHERE id = " + userId;

// Broad catch
try {
    riskyOperation();
} catch (Exception) {
    console.log("Caught exception");
}
'''
    
    # Get repair engines
    engines = get_repair_engines()
    
    # Find generic engine
    generic_engine = None
    for engine in engines:
        if engine.language == "generic":
            generic_engine = engine
            break
    
    if not generic_engine:
        print("❌ Generic repair engine not found!")
        return False
    
    print("✅ Generic repair engine found")
    
    # Apply repair
    result = generic_engine.repair("test.js", original_code, [])
    
    print(f"Applied fixes: {result.applied_fixes}")
    print(f"Number of fixes applied: {len(result.applied_fixes)}")
    
    if len(result.applied_fixes) == 0:
        print("❌ No fixes were applied!")
        return False
    
    print("\n=== ORIGINAL CODE ===")
    print(original_code)
    
    print("\n=== REPAIRED CODE ===")
    print(result.patched_text)
    
    # Check if specific fixes were applied
    repaired_code = result.patched_text
    
    checks = [
        ("HTTP to HTTPS", "https://" in repaired_code),
        ("Secret redacted", "# AUTOFIX redacted:" in repaired_code),
        ("SQL concat commented", "/* AUTOFIX review:" in repaired_code),
    ]
    
    print("\n=== FIX VERIFICATION ===")
    all_passed = True
    for check_name, passed in checks:
        status = "✅" if passed else "❌"
        print(f"{status} {check_name}: {passed}")
        if not passed:
            all_passed = False
    
    return all_passed

if __name__ == "__main__":
    print("🧪 Testing Repair Engines")
    print("=" * 50)
    
    python_ok = test_python_repair()
    generic_ok = test_generic_repair()
    
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS")
    print("=" * 50)
    
    if python_ok and generic_ok:
        print("🎉 All tests passed! Repair engines are working correctly.")
    else:
        print("❌ Some tests failed! Repair engines need fixing.")
        if not python_ok:
            print("   - Python repair engine has issues")
        if not generic_ok:
            print("   - Generic repair engine has issues")
