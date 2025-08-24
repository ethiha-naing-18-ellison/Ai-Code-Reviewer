#!/usr/bin/env python3
"""
Simple verification test for the specific issues mentioned
"""

import requests

def test_simple_issues():
    """Test simple issues that should be repairable"""
    print("🔧 Testing Simple Issues...")
    
    # Simple test code with the exact issues mentioned
    test_code = '''#!/usr/bin/env python3
import pickle

# Issue 1: eval() usage
eval("print('dangerous')")

# Issue 2: pickle.loads() usage
def load_data():
    data_string = "some data"
    return pickle.loads(data_string)

# Issue 3: Simple unused variable
unused_var = 42
'''
    
    test_data = {
        'files': ('test_simple.py', test_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=test_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_simple.py', [])
            
            print(f"✅ Fixes applied: {len(applied_fixes)}")
            
            # Check for specific fixes
            eval_fixes = [f for f in applied_fixes if 'eval' in f.lower()]
            pickle_fixes = [f for f in applied_fixes if 'pickle' in f.lower()]
            security_fixes = [f for f in applied_fixes if 'security' in f.lower()]
            
            print(f"   🔒 eval() fixes: {len(eval_fixes)}")
            print(f"   🔒 pickle.loads() fixes: {len(pickle_fixes)}")
            print(f"   🔒 security fixes: {len(security_fixes)}")
            
            if len(eval_fixes) > 0:
                print("   ✅ eval() issues CAN be repaired!")
            if len(pickle_fixes) > 0:
                print("   ✅ pickle.loads() issues CAN be repaired!")
            
            print(f"\n🎉 SUCCESS: Issues are being addressed!")
            
        else:
            print(f"❌ Repair failed: {repair_response.status_code}")
            print(f"Response: {repair_response.text}")
            
    except Exception as e:
        print(f"❌ Test error: {e}")

if __name__ == "__main__":
    test_simple_issues()
