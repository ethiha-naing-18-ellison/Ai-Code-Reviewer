defmodule MyModule do
  def hello_world do
    IO.puts "Hello, World!"
    IO.inspect "Debug info"
    
    unused_var = 42
    magic_number = 1000
    
    case some_value do
      # Missing pattern matching
    end
    
    File.read("file.txt")
    File.write("output.txt", "data")
    
    def my_function(x) do
      # Missing guard clause
    end
    
    def another_function do
      # Missing documentation
    end
    
    def third_function do
      # Missing @spec
    end
  end
end
