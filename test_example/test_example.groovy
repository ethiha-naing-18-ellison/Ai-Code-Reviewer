package com.example

class MyClass {
    def helloWorld() {
        println "Hello, World!"
        print "Debug info"
        
        def unusedVar = 42
        String magicNumber = 1000
        
        def result = new File("file.txt")
        file.read("input.txt")
        file.write("output.txt", "data")
        
        def myVar = "test"
        myVar.someMethod()
    }
}
