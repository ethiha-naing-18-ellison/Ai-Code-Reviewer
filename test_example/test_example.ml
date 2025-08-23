let hello_world () =
  print_string "Hello, World!\n";
  print_endline "Debug info";
  Printf.printf "Formatted output\n";
  
  let unused_var = 42 in
  let magic_number = 1000 in
  
  let mutable_var = ref 0 in
  mutable_var := 1;
  
  let my_function x =
    (* Missing type annotation *)
    x + 1
  in
  
  let unsafe_function x =
    (* Unsafe function *)
    Obj.magic x
  in
  
  let file_function () =
    (* Missing error handling *)
    open_in "file.txt"
  in
  
  let list_function lst =
    (* Missing module open *)
    List.length lst
  in
  
  my_function 42
