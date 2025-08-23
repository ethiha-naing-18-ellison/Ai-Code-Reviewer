-- Lua file with common issues
local api_key = "sk-1234567890abcdef" -- Hardcoded secret

function badMethod()
  print("Debug info") -- print in production
  
  -- Unused variables
  local unused_var = "this is never used"
  another_unused = "also never used" -- global variable
  
  -- Magic number
  if #unused_var > 1000 then
    print("Large string")
  end
  
  -- Global variables
  globalVar = "bad practice"
  
  -- Missing local in for loop
  for i = 1, 10 do
    print(i)
  end
  
  -- Table access without quotes
  local table = {}
  local value = table[key]
  
  -- String concatenation
  local message = "Hello" .. " " .. "World"
  
  -- nil comparison
  if value == nil then
    print("value is nil")
  end
end

-- Unused function
function unusedFunction()
  print("Never called")
end
