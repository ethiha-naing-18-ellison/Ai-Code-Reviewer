import java.util.List;
import java.util.Map;
import java.util.Set;
import java.io.IOException; // Unused import
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;

public class BadExample {
    private String api_key = "sk-1234567890abcdef"; // Hardcoded secret
    
    public void badMethod() {
        System.out.println("Debug info"); // System.out in production
        
        // Raw types
        List items = new ArrayList();
        Map config = new HashMap();
        Set names = new HashSet();
        
        // Unused variable
        String unused_var = "this is never used";
        
        // Missing semicolon
        int x = 5
        int y = 10
        
        // Magic number
        if (x > 1000) {
            System.out.println("Large number");
        }
        
        // String concatenation
        String message = "Hello " + "World";
        
        // Broad exception catching
        try {
            // Some operation
        } catch (Exception e) {
            // Handle exception
        }
    }
    
    // Unused method
    private void unusedMethod() {
        System.out.println("Never called");
    }
}
