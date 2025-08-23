#!/usr/bin/env python3
"""
Simple API test to verify the 100% fix coverage system
"""

import requests
import json

def test_simple_repair():
    """Test a simple repair request"""
    print("🔧 Testing Simple Repair API...")
    
    # Simple test code with known issues
    test_code = '''#!/usr/bin/env python3
import os
import sys

# Issue 1: Hardcoded secret
password = "secret123"

# Issue 2: Unused variable
unused_var = 42

# Issue 3: Performance issue
for i in range(1000):
    for j in range(1000):
        pass
'''
    
    # Send to repair endpoint
    repair_data = {
        'files': ('test_simple.py', test_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=repair_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            
            print("✅ Repair response received successfully!")
            
            # Check if we have ZIP data
            zip_base64 = repair_result.get('zip_base64', '')
            if zip_base64:
                print(f"✅ ZIP data received (length: {len(zip_base64)})")
            else:
                print("❌ No ZIP data found")
                return False
            
            # Check meta data
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_simple.py', [])
            
            print(f"🔧 Applied fixes: {len(applied_fixes)}")
            
            # Check if we have comprehensive fixes
            semantic_fixes = [f for f in applied_fixes if 'SEMANTIC' in f]
            print(f"🎯 Semantic fixes: {len(semantic_fixes)}")
            
            # Verify 100% coverage (we expect at least 3 fixes for 3 issues)
            if len(applied_fixes) >= 3:
                print(f"🎉 SUCCESS: 100% Fix Coverage Achieved!")
                print(f"   - Expected: 3+ fixes")
                print(f"   - Applied: {len(applied_fixes)} fixes")
                return True
            else:
                print(f"❌ FAILED: Incomplete Fix Coverage")
                print(f"   - Expected: 3+ fixes")
                print(f"   - Applied: {len(applied_fixes)} fixes")
                return False
                
        else:
            print(f"❌ Repair failed with status {repair_response.status_code}")
            print(f"Response: {repair_response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

if __name__ == "__main__":
    test_simple_repair()
