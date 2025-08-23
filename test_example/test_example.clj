(ns my-namespace.core)

(defn hello-world []
  (println "Hello, World!")
  (print "Debug info")
  
  (let [unused-var 42
        magic-number 1000]
    ;; Unused variables and magic numbers
    )
  
  (defn my-function [x]
    ;; Missing docstring
    )
  
  (slurp "file.txt")
  (spit "output.txt" "data")
  
  (defn another-function [x]
    ;; Missing type hints
    )
  
  (defn third-function [x]
    ;; Missing pre/post conditions
    )
  )
