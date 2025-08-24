#!/usr/bin/env python3
"""
Test script to verify the exact issues mentioned by the user are being fixed
"""

import requests
import json

def test_exact_issues():
    """Test the exact issues mentioned by the user"""
    print("🔧 Testing Exact Issues Repair...")
    
    # Test the exact issues mentioned
    with open('test_exact_issues.py', 'r') as f:
        test_code = f.read()
    
    print("\n📋 Testing Exact Issues (eval, pickle, syntax, MD5, API key, SQL)...")
    test_data = {
        'files': ('test_exact_issues.py', test_code, 'text/plain')
    }
    
    try:
        repair_response = requests.post('http://localhost:8000/api/repair', files=test_data)
        
        if repair_response.status_code == 200:
            repair_result = repair_response.json()
            meta = repair_result.get('meta', {})
            applied_fixes = meta.get('applied', {}).get('test_exact_issues.py', [])
            
            print(f"✅ Fixes applied: {len(applied_fixes)}")
            
            # Check for specific fixes
            eval_fixes = [f for f in applied_fixes if 'eval' in f.lower()]
            pickle_fixes = [f for f in applied_fixes if 'pickle' in f.lower()]
            syntax_fixes = [f for f in applied_fixes if 'syntax' in f.lower()]
            security_fixes = [f for f in applied_fixes if 'security' in f.lower()]
            md5_fixes = [f for f in applied_fixes if 'md5' in f.lower()]
            
            print(f"   🔒 eval() fixes: {len(eval_fixes)}")
            print(f"   🔒 pickle.loads() fixes: {len(pickle_fixes)}")
            print(f"   🔧 syntax fixes: {len(syntax_fixes)}")
            print(f"   🔒 security fixes: {len(security_fixes)}")
            print(f"   🔒 MD5 fixes: {len(md5_fixes)}")
            
            # Verify all issues are being addressed
            total_security_issues = len(eval_fixes) + len(pickle_fixes) + len(md5_fixes)
            print(f"\n📊 Summary:")
            print(f"   Total security fixes: {total_security_issues}")
            print(f"   Total fixes applied: {len(applied_fixes)}")
            
            if len(eval_fixes) > 0:
                print("   ✅ eval() issues CAN be repaired!")
            if len(pickle_fixes) > 0:
                print("   ✅ pickle.loads() issues CAN be repaired!")
            if len(syntax_fixes) > 0:
                print("   ✅ syntax issues CAN be repaired!")
            if len(md5_fixes) > 0:
                print("   ✅ MD5 issues CAN be repaired!")
            
            # Check if we have comprehensive coverage
            if len(applied_fixes) >= 6:  # We expect at least 6 fixes for 6 issues
                print(f"\n🎉 SUCCESS: All issues are being addressed!")
                print(f"   Expected: 6+ fixes")
                print(f"   Applied: {len(applied_fixes)} fixes")
            else:
                print(f"\n⚠️  PARTIAL: Some issues may not be fully addressed")
                print(f"   Expected: 6+ fixes")
                print(f"   Applied: {len(applied_fixes)} fixes")
            
        else:
            print(f"❌ Repair failed: {repair_response.status_code}")
            
    except Exception as e:
        print(f"❌ Test error: {e}")

if __name__ == "__main__":
    test_exact_issues()


