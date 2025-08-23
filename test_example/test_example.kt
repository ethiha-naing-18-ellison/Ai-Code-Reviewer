// Kotlin file with common issues
import java.util.* // Unused import

class BadExample {
    private val api_key = "sk-1234567890abcdef" // Hardcoded secret
    
    fun badMethod() {
        println("Debug info") // println in production
        
        // Unused variables
        val unused_var = "this is never used"
        var another_unused = "also never used"
        
        // Force unwrapping
        val dangerous: String? = null
        val forced = dangerous!!
        
        // Magic number
        if (unused_var.length > 1000) {
            println("Large string")
        }
        
        // Unsafe cast
        val obj: Any = "string"
        val str = obj as String
        
        // Mutable collections
        val mutableList = mutableListOf<String>()
        val mutableMap = mutableMapOf<String, String>()
        
        // var when val could be used
        var shouldBeVal = "this never changes"
    }
    
    // Unused method
    private fun unusedMethod() {
        println("Never called")
    }
}
