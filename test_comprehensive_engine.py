#!/usr/bin/env python3
"""
Direct test for the Comprehensive Repair Engine
"""

import requests
import json

def test_comprehensive_engine_directly():
    """Test the comprehensive engine directly"""
    print("🔧 Testing Comprehensive Repair Engine Directly...")
    
    # Test with a simple file that has known issues
    test_code = '''#!/usr/bin/env python3
import os
import sys

# Issue 1: Hardcoded secret
password = "secret123"

# Issue 2: SQL injection
user_input = input("Enter name: ")
query = "SELECT * FROM users WHERE name = '" + user_input + "'"

# Issue 3: Unused variable
unused_var = 42

# Issue 4: Unused import
import math

# Issue 5: Performance issue
for i in range(1000):
    for j in range(1000):
        pass
'''
    
    # Send to repair endpoint
    repair_data = {
        'files': ('test_comprehensive.py', test_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=repair_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            
            print("✅ Repair response received")
            print(f"Status: {repair_result.get('status', 'unknown')}")
            
            # Check applied fixes
            applied_fixes = repair_result.get('meta', {}).get('applied', {}).get('test_comprehensive.py', [])
            print(f"🔧 Applied fixes ({len(applied_fixes)}):")
            for fix in applied_fixes:
                print(f"   - {fix}")
            
            # Check if comprehensive engine was used
            comprehensive_used = any('COMPREHENSIVE' in fix for fix in applied_fixes)
            print(f"🎯 Comprehensive engine used: {comprehensive_used}")
            
            # Get patched code
            patched_files = repair_result.get('patched_files', {})
            if 'test_comprehensive.py' in patched_files:
                patched_code = patched_files['test_comprehensive.py']
                
                # Count TODO comments
                todo_count = patched_code.count('# TODO')
                print(f"📝 TODO comments found: {todo_count}")
                
                # Show the patched code
                print(f"\n📄 Patched Code:")
                print(patched_code)
                
                return todo_count >= 5  # Should have at least 5 fixes
            else:
                print("❌ No patched file found")
                return False
        else:
            print(f"❌ Repair failed with status {repair_response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

if __name__ == "__main__":
    test_comprehensive_engine_directly()
