-module(my_module).

-export([hello_world/0]).

hello_world() ->
    io:format("Hello, World!~n"),
    io:write("Debug info"),
    
    UnusedVar = 42,
    MagicNumber = 1000,
    
    file:read_file("file.txt"),
    file:write_file("output.txt", "data"),
    
    case SomeValue of
        % Missing pattern matching
    end.
