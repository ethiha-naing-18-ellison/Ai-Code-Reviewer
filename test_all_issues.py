#!/usr/bin/env python3
"""
Comprehensive test for all the issues mentioned by the user
"""

import requests
import json

def test_complex_issues():
    """Test the complex issues that were mentioned"""
    print("🔧 Testing Complex Issues Repair...")
    
    # Test Python file with eval, pickle, syntax errors
    with open('test_complex_issues.py', 'r') as f:
        python_code = f.read()
    
    # Test Scala file with var vs val issues
    with open('test_complex_issues.scala', 'r') as f:
        scala_code = f.read()
    
    # Test Python issues
    print("\n📋 Testing Python Issues...")
    python_data = {
        'files': ('test_complex_issues.py', python_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=python_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_complex_issues.py', [])
            
            print(f"✅ Python fixes applied: {len(applied_fixes)}")
            for fix in applied_fixes:
                print(f"   - {fix}")
            
            # Check for specific fixes
            eval_fixes = [f for f in applied_fixes if 'eval' in f.lower()]
            pickle_fixes = [f for f in applied_fixes if 'pickle' in f.lower()]
            syntax_fixes = [f for f in applied_fixes if 'syntax' in f.lower()]
            
            print(f"   🔒 eval() fixes: {len(eval_fixes)}")
            print(f"   🔒 pickle.loads() fixes: {len(pickle_fixes)}")
            print(f"   🔧 syntax fixes: {len(syntax_fixes)}")
            
        else:
            print(f"❌ Python repair failed: {repair_response.status_code}")
            
    except Exception as e:
        print(f"❌ Python test error: {e}")
    
    # Test Scala issues
    print("\n📋 Testing Scala Issues...")
    scala_data = {
        'files': ('test_complex_issues.scala', scala_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=scala_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_complex_issues.scala', [])
            
            print(f"✅ Scala fixes applied: {len(applied_fixes)}")
            for fix in applied_fixes:
                print(f"   - {fix}")
            
            # Check for specific fixes
            var_fixes = [f for f in applied_fixes if 'var' in f.lower() or 'mutable' in f.lower()]
            security_fixes = [f for f in applied_fixes if 'security' in f.lower()]
            
            print(f"   🔧 var/val fixes: {len(var_fixes)}")
            print(f"   🔒 security fixes: {len(security_fixes)}")
            
        else:
            print(f"❌ Scala repair failed: {repair_response.status_code}")
            
    except Exception as e:
        print(f"❌ Scala test error: {e}")

if __name__ == "__main__":
    test_complex_issues()

