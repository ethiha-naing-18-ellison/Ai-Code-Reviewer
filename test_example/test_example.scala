// Scala file with common issues
import java.util._ // Unused import

class BadExample {
  private val api_key = "sk-1234567890abcdef" // Hardcoded secret
  
  def badMethod(): Unit = {
    println("Debug info") // println in production
    
    // Unused variables
    val unused_var = "this is never used"
    var another_unused = "also never used"
    
    // Magic number
    if (unused_var.length > 1000) {
      println("Large string")
    }
    
    // Mutable collections
    val mutableList = scala.collection.mutable.ListBuffer[String]()
    val mutableMap = scala.collection.mutable.Map[String, String]()
    
    // var when val could be used
    var shouldBeVal = "this never changes"
    
    // null usage
    val nullValue: String = null
    
    // return statement
    return "bad functional style"
  }
  
  // Unused method
  private def unusedMethod(): Unit = {
    println("Never called")
  }
}
