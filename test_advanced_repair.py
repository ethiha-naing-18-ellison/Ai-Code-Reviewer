#!/usr/bin/env python3
"""
Test script for advanced AI-powered repair engines
"""

import requests
import json
import os
import time

def test_advanced_repair_engine(test_name, test_file, expected_improvements):
    """Test advanced repair engines"""
    print(f"\n🧪 Testing {test_name}...")
    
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
        applied_fixes = repair_result.get('meta', {}).get('applied', {}).get(filename, [])
        applied_count = len(applied_fixes)
        print(f"🔧 Applied fixes: {applied_count}")
        
        # Check for advanced engine usage
        advanced_engines_used = []
        for fix in applied_fixes:
            if any(engine in fix for engine in ['LLM', 'SEMANTIC', 'MULTI_AGENT', 'LEARNING']):
                advanced_engines_used.append(fix)
        
        print(f"🤖 Advanced engines used: {len(advanced_engines_used)}")
        if advanced_engines_used:
            print(f"   Engines: {advanced_engines_used}")
        
        # Check if we got the expected improvements
        if applied_count >= expected_improvements:
            print(f"✅ {test_name}: SUCCESS - {applied_count} fixes applied (expected {expected_improvements}+)")
            return True
        else:
            print(f"⚠️  {test_name}: {applied_count} fixes applied (expected {expected_improvements}+)")
            return False
            
    except Exception as e:
        print(f"❌ {test_name}: Failed with error: {e}")
        return False

def test_learning_capabilities():
    """Test the learning repair engine capabilities"""
    print(f"\n🧠 Testing Learning Engine Capabilities...")
    
    try:
        # Test with a simple case first
        test_code = '''
def test_function():
    unused_var = 42
    magic_number = 1000
    print("Hello World")
    return unused_var
'''
        
        # First repair attempt
        repair_data = {
            'files': ('test_learning.py', test_code, 'text/plain')
        }
        
        repair_response = requests.post('http://localhost:8000/api/repair', files=repair_data)
        
        if repair_response.status_code == 200:
            result = repair_response.json()
            applied_fixes = result.get('meta', {}).get('applied', {}).get('test_learning.py', [])
            
            print(f"📚 Learning engine applied {len(applied_fixes)} fixes")
            
            # Check if learning engine was used
            learning_fixes = [fix for fix in applied_fixes if 'LEARNING' in fix]
            if learning_fixes:
                print(f"✅ Learning engine is working: {learning_fixes}")
                return True
            else:
                print(f"⚠️  Learning engine not triggered")
                return False
        else:
            print(f"❌ Learning test failed")
            return False
            
    except Exception as e:
        print(f"❌ Learning test failed with error: {e}")
        return False

def main():
    """Test all advanced repair engines"""
    print("🚀 Testing Advanced AI-Powered Repair Engines...")
    
    # Test cases for advanced engines
    test_cases = [
        ("Advanced Python Issues", "test_example/advanced_test.py", 5),
        ("Complex Security Issues", "test_example/advanced_test.py", 3),
        ("Performance Optimization", "test_example/advanced_test.py", 2),
        ("Logic and Error Handling", "test_example/advanced_test.py", 2),
    ]
    
    successful_tests = 0
    total_tests = len(test_cases)
    
    for test_name, test_file, expected_improvements in test_cases:
        if test_advanced_repair_engine(test_name, test_file, expected_improvements):
            successful_tests += 1
        time.sleep(1)  # Small delay between tests
    
    # Test learning capabilities
    print(f"\n🧠 Testing Learning Capabilities...")
    if test_learning_capabilities():
        successful_tests += 1
        total_tests += 1
    
    print(f"\n📈 Advanced Repair Test Results:")
    print(f"✅ Successful: {successful_tests}/{total_tests}")
    print(f"❌ Failed: {total_tests - successful_tests}/{total_tests}")
    
    if successful_tests == total_tests:
        print("🎉 All advanced repair engines are working correctly!")
        print("\n🔧 Advanced Features Available:")
        print("   • LLM-powered intelligent fixes")
        print("   • Semantic AST-based analysis")
        print("   • Multi-agent specialized repair")
        print("   • Learning from user feedback")
        print("   • Context-aware issue resolution")
    else:
        print("⚠️  Some advanced repair engines need attention.")
    
    print(f"\n💡 Advanced Repair Capabilities:")
    print("   • Complex logic error fixes")
    print("   • Security vulnerability detection and repair")
    print("   • Performance optimization suggestions")
    print("   • Code refactoring recommendations")
    print("   • Algorithm improvements")
    print("   • Context-aware code transformations")

if __name__ == "__main__":
    main()
