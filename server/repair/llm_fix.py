import re
import json
import os
from typing import List, Optional
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class LLMRepairEngine(RepairEngineBase):
    language = "generic"
    extensions = ("*",)  # Works with all file types
    
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = "gpt-4"  # Can be changed to other models
        self.max_tokens = 2000
        self.temperature = 0.1  # Low temperature for consistent code generation
    
    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        if not issues:
            return RepairResult(patched_text=source, applied_fixes=[])
        
        try:
            # Create intelligent prompt for LLM
            prompt = self._create_repair_prompt(path, source, issues)
            
            # Call LLM API
            fixed_code = self._call_llm_api(prompt)
            
            # Validate and clean the response
            if fixed_code and fixed_code.strip() != source.strip():
                return RepairResult(
                    patched_text=fixed_code, 
                    applied_fixes=[f"LLM.ADVANCED_FIX.{len(issues)}_ISSUES"]
                )
            else:
                return RepairResult(patched_text=source, applied_fixes=[])
                
        except Exception as e:
            # Fallback to original code if LLM fails
            print(f"LLM repair failed for {path}: {e}")
            return RepairResult(patched_text=source, applied_fixes=[])
    
    def _create_repair_prompt(self, path: str, source: str, issues: List[Issue]) -> str:
        """Create an intelligent prompt for the LLM"""
        
        # Group issues by type for better context
        issue_groups = {}
        for issue in issues:
            issue_type = issue.type if hasattr(issue, 'type') else 'general'
            if issue_type not in issue_groups:
                issue_groups[issue_type] = []
            issue_groups[issue_type].append(issue)
        
        # Build detailed prompt
        prompt = f"""You are an expert code reviewer and fixer. Fix the following code issues:

FILE: {path}

ORIGINAL CODE:
```{self._get_language_from_path(path)}
{source}
```

ISSUES TO FIX:
"""
        
        for issue_type, type_issues in issue_groups.items():
            prompt += f"\n{issue_type.upper()} ISSUES:\n"
            for issue in type_issues:
                prompt += f"- Line {issue.lineStart}: {issue.title}\n"
        
        prompt += f"""

INSTRUCTIONS:
1. Fix ALL the issues mentioned above
2. Maintain the original code structure and style
3. Only provide the corrected code, no explanations
4. Ensure the code is syntactically correct
5. Preserve comments and documentation
6. Keep the same indentation style

CORRECTED CODE:
```{self._get_language_from_path(path)}
"""
        
        return prompt
    
    def _get_language_from_path(self, path: str) -> str:
        """Extract language from file path"""
        ext = os.path.splitext(path)[1].lower()
        language_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.cs': 'csharp',
            '.cpp': 'cpp',
            '.c': 'c',
            '.go': 'go',
            '.rs': 'rust',
            '.php': 'php',
            '.rb': 'ruby',
            '.swift': 'swift',
            '.kt': 'kotlin',
            '.scala': 'scala',
            '.dart': 'dart',
            '.lua': 'lua',
            '.pl': 'perl',
            '.sh': 'bash',
            '.ps1': 'powershell',
            '.sql': 'sql',
            '.r': 'r',
            '.m': 'objective-c',
            '.hs': 'haskell',
            '.ml': 'ocaml',
            '.fs': 'fsharp',
            '.ex': 'elixir',
            '.clj': 'clojure',
            '.erl': 'erlang',
            '.groovy': 'groovy',
            '.nim': 'nim',
            '.cr': 'crystal'
        }
        return language_map.get(ext, 'text')
    
    def _call_llm_api(self, prompt: str) -> Optional[str]:
        """Call the LLM API to get fixes"""
        try:
            import openai
            
            if not self.api_key:
                # Fallback to a simple rule-based approach if no API key
                return self._fallback_repair(prompt)
            
            client = openai.OpenAI(api_key=self.api_key)
            
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert code reviewer and fixer. Provide only corrected code without explanations."
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            # Extract code from response
            content = response.choices[0].message.content
            return self._extract_code_from_response(content)
            
        except ImportError:
            print("OpenAI library not installed, using fallback repair")
            return self._fallback_repair(prompt)
        except Exception as e:
            print(f"LLM API call failed: {e}")
            return self._fallback_repair(prompt)
    
    def _extract_code_from_response(self, response: str) -> str:
        """Extract code from LLM response"""
        # Look for code blocks
        code_block_pattern = r'```(?:[a-zA-Z]*)\n(.*?)\n```'
        matches = re.findall(code_block_pattern, response, re.DOTALL)
        
        if matches:
            return matches[0].strip()
        
        # If no code blocks, return the whole response
        return response.strip()
    
    def _fallback_repair(self, prompt: str) -> str:
        """Fallback repair when LLM is not available"""
        # Extract original code from prompt
        code_match = re.search(r'ORIGINAL CODE:\n```[a-zA-Z]*\n(.*?)\n```', prompt, re.DOTALL)
        if code_match:
            return code_match.group(1)
        return ""

ENGINE = LLMRepairEngine()
