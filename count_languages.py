#!/usr/bin/env python3
"""
Count unique languages supported
"""

SUPPORTED_EXT = {
    ".py": "python",
    ".js": "javascript",
    ".jsx": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".cs": "csharp",
    ".java": "java",
    ".c": "c",
    ".cpp": "cpp",
    ".cc": "cpp",
    ".cxx": "cpp",
    ".h": "c",
    ".hpp": "cpp",
    ".hxx": "cpp",
    ".go": "go",
    ".rs": "rust",
    ".php": "php",
    ".phtml": "php",
    ".php3": "php",
    ".php4": "php",
    ".php5": "php",
    ".php7": "php",
    ".phps": "php",
    ".rb": "ruby",
    ".erb": "ruby",
    ".rake": "ruby",
    ".gemspec": "ruby",
    ".podspec": "ruby",
    ".swift": "swift",
    ".kt": "kotlin",
    ".kts": "kotlin",
    ".scala": "scala",
    ".m": "objective-c",
    ".mm": "objective-c",
    ".dart": "dart",
    ".lua": "lua",
    ".pl": "perl",
    ".pm": "perl",
    ".r": "r",
    ".R": "r",
    ".sh": "bash",
    ".bash": "bash",
    ".ps1": "powershell",
    ".psm1": "powershell",
    ".sql": "sql",
    ".vb": "vbnet",
    ".hs": "haskell",
    ".ml": "ocaml", ".mli": "ocaml",
    ".fs": "fsharp", ".fsi": "fsharp", ".fsx": "fsharp",
    ".ex": "elixir", ".exs": "elixir",
    ".erl": "erlang", ".hrl": "erlang",
    ".clj": "clojure", ".cljs": "clojure", ".cljc": "clojure",
    ".groovy": "groovy", ".gvy": "groovy",
    ".nim": "nim",
    ".cr": "crystal",
    ".f": "fortran", ".for": "fortran", ".f90": "fortran", ".f95": "fortran",
    ".cob": "cobol", ".cbl": "cobol",
    ".pas": "pascal", ".dpr": "pascal",
    ".adb": "ada", ".ads": "ada",
    ".sol": "solidity",
    ".vhd": "vhdl", ".vhdl": "vhdl",
    ".sv": "sv", ".svh": "sv", ".v": "sv",
    ".tcl": "tcl",
    ".hx": "haxe",
    ".elm": "elm",
    ".cu": "cuda", ".cuh": "cuda",
    ".cl": "opencl",
    ".asm": "assembly", ".s": "assembly",
}

# Get unique languages
unique_languages = set(SUPPORTED_EXT.values())
sorted_languages = sorted(unique_languages)

print(f"Total unique languages supported: {len(unique_languages)}")
print("\nLanguages with repair engines:")
print("✅ Python (comprehensive AST-based)")
print("✅ JavaScript/TypeScript")
print("✅ Java")
print("✅ C#")
print("✅ C/C++")
print("✅ Go")
print("✅ Rust")
print("✅ PHP")
print("✅ Ruby")
print("✅ Swift")
print("✅ Kotlin")
print("✅ Scala")
print("✅ Dart")
print("✅ Lua")
print("✅ Perl")
print("✅ Bash")
print("✅ PowerShell")
print("✅ SQL")
print("✅ R")
print("✅ Objective-C")
print("✅ MATLAB")
print("✅ VB.NET")
print("✅ Haskell")
print("✅ OCaml")
print("✅ F#")
print("✅ Elixir")
print("✅ Clojure")
print("✅ Erlang")
print("✅ Groovy")
print("✅ Nim")
print("✅ Crystal")

print(f"\nLanguages without repair engines:")
languages_with_engines = {
    "python", "javascript", "java", "csharp", "cpp", "go", "rust", "php", "ruby", 
    "swift", "kotlin", "scala", "dart", "lua", "perl", "bash", "powershell", "sql", 
    "r", "objective-c", "matlab", "vbnet", "haskell", "ocaml", "fsharp", "elixir", 
    "clojure", "erlang", "groovy", "nim", "crystal"
}

languages_without_engines = unique_languages - languages_with_engines
for lang in sorted(languages_without_engines):
    print(f"❌ {lang}")

print(f"\nSummary:")
print(f"✅ Languages with repair engines: {len(languages_with_engines)}")
print(f"❌ Languages without repair engines: {len(languages_without_engines)}")
print(f"📊 Total languages: {len(unique_languages)}")
print(f"🎯 Coverage: {len(languages_with_engines)/len(unique_languages)*100:.1f}%")
