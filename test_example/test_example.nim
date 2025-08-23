proc helloWorld() =
  echo "Hello, World!"
  print "Debug info"
  
  var unusedVar = 42
  let magicNumber = 1000
  
  var myVar = "test"
  
  readFile("file.txt")
  writeFile("output.txt", "data")
  
  proc myFunction(x) =
    # Missing type annotation
    discard
  
  proc anotherFunction(x: int) =
    # Missing documentation
    discard
  
  proc thirdFunction(x: int): int =
    # Missing return type
    discard
  
  someFunction() # Missing discard
