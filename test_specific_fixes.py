#!/usr/bin/env python3
"""
Test script for the specific issues mentioned by the user
"""

import requests
import json

def test_specific_issues():
    """Test the specific issues mentioned by the user"""
    print("🔧 Testing Specific Issues Repair...")
    
    # Test Python file with eval, pickle, syntax errors
    with open('test_specific_issues.py', 'r') as f:
        python_code = f.read()
    
    # Test Scala file with var vs val issues
    with open('test_specific_issues.scala', 'r') as f:
        scala_code = f.read()
    
    # Test Python issues
    print("\n📋 Testing Python Issues (eval, pickle, syntax)...")
    python_data = {
        'files': ('test_specific_issues.py', python_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=python_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_specific_issues.py', [])
            
            print(f"✅ Python fixes applied: {len(applied_fixes)}")
            
            # Check for specific fixes
            eval_fixes = [f for f in applied_fixes if 'eval' in f.lower()]
            pickle_fixes = [f for f in applied_fixes if 'pickle' in f.lower()]
            syntax_fixes = [f for f in applied_fixes if 'syntax' in f.lower()]
            security_fixes = [f for f in applied_fixes if 'security' in f.lower()]
            
            print(f"   🔒 eval() fixes: {len(eval_fixes)}")
            print(f"   🔒 pickle.loads() fixes: {len(pickle_fixes)}")
            print(f"   🔧 syntax fixes: {len(syntax_fixes)}")
            print(f"   🔒 security fixes: {len(security_fixes)}")
            
            if len(eval_fixes) > 0:
                print("   ✅ eval() issues CAN be repaired!")
            if len(pickle_fixes) > 0:
                print("   ✅ pickle.loads() issues CAN be repaired!")
            if len(syntax_fixes) > 0:
                print("   ✅ syntax issues CAN be repaired!")
            
        else:
            print(f"❌ Python repair failed: {repair_response.status_code}")
            
    except Exception as e:
        print(f"❌ Python test error: {e}")
    
    # Test Scala issues
    print("\n📋 Testing Scala Issues (var vs val)...")
    scala_data = {
        'files': ('test_specific_issues.scala', scala_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=scala_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_specific_issues.scala', [])
            
            print(f"✅ Scala fixes applied: {len(applied_fixes)}")
            
            # Check for specific fixes
            var_fixes = [f for f in applied_fixes if 'var' in f.lower() or 'mutable' in f.lower()]
            
            print(f"   🔧 var/val fixes: {len(var_fixes)}")
            
            if len(var_fixes) > 0:
                print("   ✅ var vs val issues CAN be repaired!")
            
        else:
            print(f"❌ Scala repair failed: {repair_response.status_code}")
            
    except Exception as e:
        print(f"❌ Scala test error: {e}")

if __name__ == "__main__":
    test_specific_issues()

