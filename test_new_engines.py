#!/usr/bin/env python3
"""
Test script for all new repair engines
"""

import requests
import json
import os
import time

def test_repair_engine(language, test_file):
    """Test a specific repair engine"""
    print(f"\n🧪 Testing {language} repair engine...")
    
    if not os.path.exists(test_file):
        print(f"❌ Test file not found: {test_file}")
        return False
    
    try:
        # Read test file
        with open(test_file, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        # Get just the filename without path
        filename = os.path.basename(test_file)
        
        # Test review endpoint
        review_data = {
            'files': (filename, source_code, 'text/plain')
        }
        
        review_response = requests.post('http://localhost:8000/api/review', files=review_data)
        
        if review_response.status_code != 200:
            print(f"❌ Review failed with status {review_response.status_code}")
            return False
        
        review_result = review_response.json()
        original_issues = len(review_result.get('issues', []))
        print(f"📊 Original issues: {original_issues}")
        
        # Test repair endpoint
        repair_data = {
            'files': (filename, source_code, 'text/plain')
        }
        
        repair_response = requests.post('http://localhost:8000/api/repair', files=repair_data)
        
        if repair_response.status_code != 200:
            print(f"❌ Repair failed with status {repair_response.status_code}")
            return False
        
        repair_result = repair_response.json()
        applied_fixes = len(repair_result.get('meta', {}).get('applied', {}).get(filename, []))
        print(f"🔧 Applied fixes: {applied_fixes}")
        
        # Check if fixes were actually applied
        if applied_fixes > 0:
            print(f"✅ {language}: SUCCESS - {applied_fixes} fixes applied")
            return True
        else:
            print(f"⚠️  {language}: No fixes applied")
            return False
            
    except Exception as e:
        print(f"❌ {language}: Failed with error: {e}")
        return False

def main():
    """Test all new repair engines"""
    print("🚀 Testing all new repair engines...")
    
    # Test cases for new engines
    test_cases = [
        ("Objective-C", "test_example/test_example.m"),
        ("MATLAB", "test_example/test_example.m"),
        ("VB.NET", "test_example/test_example.vb"),
        ("Haskell", "test_example/test_example.hs"),
        ("OCaml", "test_example/test_example.ml"),
        ("F#", "test_example/test_example.fs"),
        ("Elixir", "test_example/test_example.ex"),
        ("Clojure", "test_example/test_example.clj"),
        ("Erlang", "test_example/test_example.erl"),
        ("Groovy", "test_example/test_example.groovy"),
        ("Nim", "test_example/test_example.nim"),
        ("Crystal", "test_example/test_example.cr"),
    ]
    
    successful_tests = 0
    total_tests = len(test_cases)
    
    for language, test_file in test_cases:
        if test_repair_engine(language, test_file):
            successful_tests += 1
        time.sleep(0.5)  # Small delay between tests
    
    print(f"\n📈 Test Results:")
    print(f"✅ Successful: {successful_tests}/{total_tests}")
    print(f"❌ Failed: {total_tests - successful_tests}/{total_tests}")
    
    if successful_tests == total_tests:
        print("🎉 All new repair engines are working correctly!")
    else:
        print("⚠️  Some repair engines need attention.")

if __name__ == "__main__":
    main()
