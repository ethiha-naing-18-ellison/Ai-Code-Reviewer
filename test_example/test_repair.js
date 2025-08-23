// Test file for generic pattern repairs

// Insecure HTTP URL
const apiUrl = "http://api.example.com/data";

// Hardcoded secret
const apiKey = "sk-1234567890abcdef";

// SQL concatenation (should be commented)
const query = "SELECT * FROM users WHERE id = " + userId;

// Broad catch
try {
    riskyOperation();
} catch (Exception) {
    console.log("Caught exception");
}

// Another broad catch
try {
    anotherRiskyOperation();
} catch (...) {
    console.log("Caught everything");
}
