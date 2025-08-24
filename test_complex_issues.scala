object TestScala {
  def main(args: Array[String]): Unit = {
    // Issue: Using var instead of val
    var mutableVariable = 42
    
    // Issue: Another var usage
    var counter = 0
    var result = 0
    
    // Performance issue: nested loops
    for (i <- 1 to 10) {
      for (j <- 1 to 10) {
        println(s"$i, $j")
      }
    }
    
    // Security issue: hardcoded secret
    val password = "secret123"
  }
}

