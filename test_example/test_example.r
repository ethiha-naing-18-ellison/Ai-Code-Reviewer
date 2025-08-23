# R file with common issues

api_key <- "sk-1234567890abcdef" # Hardcoded secret

badMethod <- function() {
  print("Debug info") # print in production
  
  # Unused variables
  unused_var <- "this is never used"
  another_unused <- "also never used"
  
  # Magic number
  if (nchar(unused_var) > 1000) {
    print("Large string")
  }
  
  # Global variables
  globalVar <<- "bad practice"
  
  # Missing library calls
  model <- lm(y ~ x, data = dataset)
  plot <- ggplot(data, aes(x, y)) + geom_point()
  
  # Unquoted strings
  data <- read.csv(file.txt)
  write.csv(data, output.txt)
  
  # Missing error handling
  result <- try(some_function())
  result <- tryCatch(some_function(), error = function(e) NULL)
  
  # Missing set.seed
  random_data <- rnorm(100)
  uniform_data <- runif(50)
  binomial_data <- rbinom(20, 10, 0.5)
}

# Unused function
unusedFunction <- function() {
  print("Never called")
}
