// Dart file with common issues
import 'dart:io'; // Unused import

class BadExample {
  final String api_key = "sk-1234567890abcdef"; // Hardcoded secret
  
  void badMethod() {
    print("Debug info"); // print in production
    
    // Unused variables
    var unused_var = "this is never used";
    dynamic another_unused = "also never used";
    
    // Magic number
    if (unused_var.length > 1000) {
      print("Large string");
    }
    
    // Force unwrapping
    String? dangerous = null;
    String forced = dangerous!;
    
    // Dynamic types
    dynamic dynamicVar = "should be typed";
    
    // var when final could be used
    var shouldBeFinal = "this never changes";
    
    // async without await
    Future<void> asyncFunction() async {
      // No await used
    }
  }
  
  // Unused method
  void _unusedMethod() {
    print("Never called");
  }
}
