// JavaScript file with common issues
var api_key = "sk-1234567890abcdef"; // Hardcoded secret

function badFunction(items, config) {
    var unused_var = "this is never used";
    
    console.log("Debug info"); // Console.log in production
    
    // Loose equality
    if (items == null) {
        return false;
    }
    
    // String concatenation
    var message = "Hello " + "World";
    
    // Dangerous eval usage
    eval("console.log('dangerous')");
    
    // innerHTML usage
    document.getElementById("output").innerHTML = message;
    
    return true;
}

// Unused variable
var unused_global = "never referenced";

// Missing semicolon
var x = 5
var y = 10

// Template literal opportunity
var fullName = "John" + " " + "Doe";
