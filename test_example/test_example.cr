def hello_world
  puts "Hello, World!"
  print "Debug info"
  
  unused_var = 42
  magic_number = 1000
  
  File.read("file.txt")
  File.write("output.txt", "data")
  
  my_var = "test"
  my_var.some_method()
  
  def my_function(x)
    # Missing type annotation
  end
  
  def another_function(x)
    # Missing nil check
    x.some_method()
  end
  
  def third_function(x)
    # Missing documentation
  end
end
