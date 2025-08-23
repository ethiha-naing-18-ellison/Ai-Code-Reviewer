open System

let helloWorld () =
    printfn "Hello, World!"
    printf "Debug info"
    
    let unusedVar = 42
    let magicNumber = 1000
    
    let mutableVar = ref 0
    mutableVar := 1
    
    let myFunction x =
        (* Missing type annotation *)
        x + 1
    
    let unsafeFunction x =
        (* Unsafe function *)
        unbox x
    
    let fileFunction () =
        (* Missing error handling *)
        File.ReadAllText "file.txt"
    
    let listFunction lst =
        (* Missing module open *)
        List.length lst
    
    let pipelineFunction x =
        (* Missing |> operator *)
        (x + 1) * 2
    
    myFunction 42
