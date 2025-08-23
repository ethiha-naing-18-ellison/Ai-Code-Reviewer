#!/usr/bin/env python3
"""
Test enhanced analysis that recognizes fixed issues
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from repair.registry import get_repair_engines
from engines.python_ast import analyze_python_file
from engines.patterns import analyze_text

def test_enhanced_analysis():
    print("🔍 Testing Enhanced Analysis (Recognizes Fixed Issues)")
    print("=" * 60)
    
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

def use_md5():
    """Function using weak MD5"""
    return hashlib.md5("password".encode()).hexdigest()

def use_eval():
    """Function using eval"""
    return eval("2 + 2")
'''
    
    print("=== STEP 1: INITIAL ANALYSIS ===")
    # Run initial analysis
    issues, metrics, tags = analyze_python_file("test.py", original_code)
    pattern_issues = analyze_text("test.py", original_code)
    all_initial_issues = issues + pattern_issues
    
    print(f"Initial issues found: {len(all_initial_issues)}")
    for issue in all_initial_issues:
        print(f"  - {issue.ruleId}: {issue.title} (line {issue.lineStart})")
    
    print("\n=== STEP 2: APPLY REPAIRS ===")
    # Apply repairs
    engines = get_repair_engines()
    python_engine = None
    for engine in engines:
        if engine.language == "python":
            python_engine = engine
            break
    
    if not python_engine:
        print("❌ Python repair engine not found!")
        return
    
    result = python_engine.repair("test.py", original_code, all_initial_issues)
    repaired_code = result.patched_text
    
    print(f"Applied fixes: {result.applied_fixes}")
    print(f"Number of fixes: {len(result.applied_fixes)}")
    
    print("\n=== STEP 3: ENHANCED ANALYSIS OF REPAIRED CODE ===")
    # Run enhanced analysis on repaired code
    repaired_issues, repaired_metrics, repaired_tags = analyze_python_file("test.py", repaired_code)
    repaired_pattern_issues = analyze_text("test.py", repaired_code)
    all_repaired_issues = repaired_issues + repaired_pattern_issues
    
    print(f"Remaining issues after repair: {len(all_repaired_issues)}")
    for issue in all_repaired_issues:
        print(f"  - {issue.ruleId}: {issue.title} (line {issue.lineStart})")
    
    print("\n=== STEP 4: COMPARISON ===")
    print(f"Original issues: {len(all_initial_issues)}")
    print(f"Remaining issues: {len(all_repaired_issues)}")
    print(f"Issues fixed: {len(all_initial_issues) - len(all_repaired_issues)}")
    
    # Check specific fixes
    original_rule_ids = {issue.ruleId for issue in all_initial_issues}
    remaining_rule_ids = {issue.ruleId for issue in all_repaired_issues}
    
    still_present = original_rule_ids.intersection(remaining_rule_ids)
    fixed = original_rule_ids - remaining_rule_ids
    new_issues = remaining_rule_ids - original_rule_ids
    
    print(f"\nIssues still present: {len(still_present)}")
    for rule_id in still_present:
        print(f"  - {rule_id}")
    
    print(f"\nIssues fixed: {len(fixed)}")
    for rule_id in fixed:
        print(f"  - {rule_id}")
    
    print(f"\nNew issues introduced: {len(new_issues)}")
    for rule_id in new_issues:
        print(f"  - {rule_id}")
    
    print("\n=== STEP 5: CODE COMPARISON ===")
    print("ORIGINAL CODE:")
    print(original_code)
    print("\nREPAIRED CODE:")
    print(repaired_code)
    
    # Success criteria
    success = len(fixed) > 0 and len(still_present) < len(original_rule_ids)
    
    print("\n" + "=" * 60)
    print("📊 ENHANCED ANALYSIS TEST RESULTS")
    print("=" * 60)
    
    if success:
        print("🎉 SUCCESS: Enhanced analysis correctly recognizes fixed issues!")
        print(f"   - Fixed {len(fixed)} out of {len(original_rule_ids)} issues")
        print(f"   - {len(still_present)} issues remain (may need manual review)")
        print("   - The repair feature is working correctly!")
    else:
        print("❌ FAILURE: Enhanced analysis needs improvement")
        print(f"   - Only fixed {len(fixed)} out of {len(original_rule_ids)} issues")
        print(f"   - {len(still_present)} issues still present")
    
    return success

if __name__ == "__main__":
    test_enhanced_analysis()
