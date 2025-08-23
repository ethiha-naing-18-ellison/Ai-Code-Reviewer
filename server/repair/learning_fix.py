import re
import json
import os
import pickle
from typing import List, Dict, Any, Optional
from datetime import datetime
try:
    from ..models import Issue
    from .base import RepairEngineBase, RepairResult
except ImportError:
    from models import Issue
    from repair.base import RepairEngineBase, RepairResult

class LearningRepairEngine(RepairEngineBase):
    """Learning repair engine that improves over time with user feedback"""
    
    language = "generic"
    extensions = ("*",)  # Works with all file types
    
    def __init__(self):
        self.learning_data_file = "repair_learning_data.pkl"
        self.learning_data = self._load_learning_data()
        self.pattern_weights = self._load_pattern_weights()
    
    def repair(self, path: str, source: str, issues: List[Issue]) -> RepairResult:
        if not issues:
            return RepairResult(patched_text=source, applied_fixes=[])
        
        try:
            # Generate repair attempt ID
            repair_id = self._generate_repair_id(path, source, issues)
            
            # Apply learned fixes
            fixed_code = self._apply_learned_fixes(source, issues)
            
            # Store repair attempt for learning
            self._store_repair_attempt(repair_id, path, source, issues, fixed_code)
            
            if fixed_code != source:
                return RepairResult(
                    patched_text=fixed_code,
                    applied_fixes=[f"LEARNING.FIX.{len(issues)}_ISSUES"]
                )
            else:
                return RepairResult(patched_text=source, applied_fixes=[])
                
        except Exception as e:
            print(f"Learning repair failed for {path}: {e}")
            return RepairResult(patched_text=source, applied_fixes=[])
    
    def learn_from_feedback(self, repair_id: str, user_feedback: str, was_helpful: bool):
        """Learn from user feedback to improve future repairs"""
        try:
            if repair_id in self.learning_data:
                repair_attempt = self.learning_data[repair_id]
                repair_attempt['feedback'] = user_feedback
                repair_attempt['was_helpful'] = was_helpful
                repair_attempt['feedback_timestamp'] = datetime.now().isoformat()
                
                # Update pattern weights based on feedback
                self._update_pattern_weights(repair_attempt, was_helpful)
                
                # Save updated learning data
                self._save_learning_data()
                
                print(f"Learning data updated for repair {repair_id}")
        except Exception as e:
            print(f"Failed to learn from feedback: {e}")
    
    def _apply_learned_fixes(self, source: str, issues: List[Issue]) -> str:
        """Apply fixes based on learned patterns"""
        fixed_code = source
        
        for issue in issues:
            # Find similar patterns in learning data
            similar_patterns = self._find_similar_patterns(issue, source)
            
            if similar_patterns:
                # Apply the most successful fix pattern
                best_pattern = self._get_best_pattern(similar_patterns)
                fixed_code = self._apply_pattern_fix(fixed_code, best_pattern)
        
        return fixed_code
    
    def _find_similar_patterns(self, issue: Issue, source: str) -> List[Dict[str, Any]]:
        """Find similar patterns in learning data"""
        similar_patterns = []
        
        for repair_id, repair_data in self.learning_data.items():
            # Check if this repair had similar issues
            for old_issue in repair_data.get('issues', []):
                if self._issues_are_similar(issue, old_issue):
                    # Check if the fix was successful
                    if repair_data.get('was_helpful', False):
                        similar_patterns.append({
                            'repair_id': repair_id,
                            'original_code': repair_data['original_code'],
                            'fixed_code': repair_data['fixed_code'],
                            'success_rate': repair_data.get('success_rate', 0.5)
                        })
        
        return similar_patterns
    
    def _issues_are_similar(self, issue1: Issue, issue2: Issue) -> bool:
        """Check if two issues are similar for learning purposes"""
        # Simple similarity check based on keywords
        desc1 = issue1.title.lower()
        desc2 = issue2.title.lower()
        
        # Extract key terms
        terms1 = set(re.findall(r'\b\w{4,}\b', desc1))
        terms2 = set(re.findall(r'\b\w{4,}\b', desc2))
        
        # Calculate similarity
        intersection = terms1.intersection(terms2)
        union = terms1.union(terms2)
        
        if union:
            similarity = len(intersection) / len(union)
            return similarity > 0.3  # 30% similarity threshold
        
        return False
    
    def _get_best_pattern(self, patterns: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get the best pattern based on success rate"""
        if not patterns:
            return {}
        
        # Sort by success rate
        patterns.sort(key=lambda x: x.get('success_rate', 0), reverse=True)
        return patterns[0]
    
    def _apply_pattern_fix(self, code: str, pattern: Dict[str, Any]) -> str:
        """Apply a learned pattern fix"""
        if not pattern:
            return code
        
        original_code = pattern.get('original_code', '')
        fixed_code = pattern.get('fixed_code', '')
        
        # Simple pattern replacement (in a real implementation, this would be more sophisticated)
        if original_code in code:
            return code.replace(original_code, fixed_code)
        
        return code
    
    def _update_pattern_weights(self, repair_attempt: Dict[str, Any], was_helpful: bool):
        """Update pattern weights based on feedback"""
        # Extract patterns from the repair attempt
        patterns = self._extract_patterns(repair_attempt)
        
        for pattern in patterns:
            if pattern in self.pattern_weights:
                # Update weight based on feedback
                current_weight = self.pattern_weights[pattern]
                if was_helpful:
                    # Increase weight for successful patterns
                    self.pattern_weights[pattern] = min(current_weight + 0.1, 1.0)
                else:
                    # Decrease weight for unsuccessful patterns
                    self.pattern_weights[pattern] = max(current_weight - 0.1, 0.0)
            else:
                # Initialize new pattern
                self.pattern_weights[pattern] = 0.5 if was_helpful else 0.0
    
    def _extract_patterns(self, repair_attempt: Dict[str, Any]) -> List[str]:
        """Extract patterns from a repair attempt"""
        patterns = []
        
        original_code = repair_attempt.get('original_code', '')
        fixed_code = repair_attempt.get('fixed_code', '')
        
        # Extract common patterns
        if original_code and fixed_code:
            # Look for common code patterns
            lines_original = original_code.split('\n')
            lines_fixed = fixed_code.split('\n')
            
            for i, (orig_line, fixed_line) in enumerate(zip(lines_original, lines_fixed)):
                if orig_line != fixed_line:
                    # Create a pattern from the difference
                    pattern = f"line_{i}:{orig_line.strip()}->{fixed_line.strip()}"
                    patterns.append(pattern)
        
        return patterns
    
    def _generate_repair_id(self, path: str, source: str, issues: List[Issue]) -> str:
        """Generate a unique ID for a repair attempt"""
        import hashlib
        
        # Create a hash from the repair context
        context = f"{path}:{hash(source)}:{len(issues)}"
        return hashlib.md5(context.encode()).hexdigest()[:8]
    
    def _store_repair_attempt(self, repair_id: str, path: str, source: str, issues: List[Issue], fixed_code: str):
        """Store a repair attempt for learning"""
        repair_attempt = {
            'repair_id': repair_id,
            'path': path,
            'original_code': source,
            'fixed_code': fixed_code,
            'issues': [{'title': issue.title, 'lineStart': issue.lineStart} for issue in issues],
            'timestamp': datetime.now().isoformat(),
            'was_helpful': None,  # Will be set by user feedback
            'feedback': None,
            'success_rate': 0.5  # Default success rate
        }
        
        self.learning_data[repair_id] = repair_attempt
        
        # Save learning data periodically
        if len(self.learning_data) % 10 == 0:  # Save every 10 attempts
            self._save_learning_data()
    
    def _load_learning_data(self) -> Dict[str, Any]:
        """Load learning data from file"""
        try:
            if os.path.exists(self.learning_data_file):
                with open(self.learning_data_file, 'rb') as f:
                    return pickle.load(f)
        except Exception as e:
            print(f"Failed to load learning data: {e}")
        
        return {}
    
    def _save_learning_data(self):
        """Save learning data to file"""
        try:
            with open(self.learning_data_file, 'wb') as f:
                pickle.dump(self.learning_data, f)
        except Exception as e:
            print(f"Failed to save learning data: {e}")
    
    def _load_pattern_weights(self) -> Dict[str, float]:
        """Load pattern weights from file"""
        weights_file = "pattern_weights.json"
        try:
            if os.path.exists(weights_file):
                with open(weights_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Failed to load pattern weights: {e}")
        
        return {}
    
    def get_learning_stats(self) -> Dict[str, Any]:
        """Get learning statistics"""
        total_attempts = len(self.learning_data)
        successful_attempts = sum(1 for data in self.learning_data.values() if data.get('was_helpful', False))
        failed_attempts = sum(1 for data in self.learning_data.values() if data.get('was_helpful') is False)
        pending_feedback = sum(1 for data in self.learning_data.values() if data.get('was_helpful') is None)
        
        return {
            'total_attempts': total_attempts,
            'successful_attempts': successful_attempts,
            'failed_attempts': failed_attempts,
            'pending_feedback': pending_feedback,
            'success_rate': successful_attempts / total_attempts if total_attempts > 0 else 0,
            'pattern_weights_count': len(self.pattern_weights)
        }

ENGINE = LearningRepairEngine()
