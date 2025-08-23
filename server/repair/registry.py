from typing import List
try:
    from .base import RepairEngineBase
except ImportError:
    try:
        from server.repair.base import RepairEngineBase
    except ImportError:
        from repair.base import RepairEngineBase

# Engines will import themselves and register via get_repair_engines()
def get_repair_engines() -> List[RepairEngineBase]:
    engines: List[RepairEngineBase] = []
    
    # Python (comprehensive AST-based)
    try:
        from .python_fix import ENGINE as PY_FIX; engines.append(PY_FIX)
    except Exception as e:
        print(f"Failed to load Python fix engine: {e}")
    
    # JavaScript/TypeScript (comprehensive pattern-based)
    try:
        from .js_ts_fix import ENGINE as JS_TS_FIX; engines.append(JS_TS_FIX)
    except Exception as e:
        print(f"Failed to load JavaScript/TypeScript fix engine: {e}")
    
    # Java (comprehensive pattern-based)
    try:
        from .java_fix import ENGINE as JAVA_FIX; engines.append(JAVA_FIX)
    except Exception as e:
        print(f"Failed to load Java fix engine: {e}")
    
    # C# (comprehensive pattern-based)
    try:
        from .csharp_fix import ENGINE as CSHARP_FIX; engines.append(CSHARP_FIX)
    except Exception as e:
        print(f"Failed to load C# fix engine: {e}")
    
    # C/C++ (comprehensive pattern-based)
    try:
        from .c_cpp_fix import ENGINE as CPP_FIX; engines.append(CPP_FIX)
    except Exception as e:
        print(f"Failed to load C/C++ fix engine: {e}")
    
    # Go (comprehensive pattern-based)
    try:
        from .go_fix import ENGINE as GO_FIX; engines.append(GO_FIX)
    except Exception as e:
        print(f"Failed to load Go fix engine: {e}")
    
    # Rust (comprehensive pattern-based)
    try:
        from .rust_fix import ENGINE as RUST_FIX; engines.append(RUST_FIX)
    except Exception as e:
        print(f"Failed to load Rust fix engine: {e}")
    
    # PHP (comprehensive pattern-based)
    try:
        from .php_fix import ENGINE as PHP_FIX; engines.append(PHP_FIX)
    except Exception as e:
        print(f"Failed to load PHP fix engine: {e}")
    
    # Ruby (comprehensive pattern-based)
    try:
        from .ruby_fix import ENGINE as RUBY_FIX; engines.append(RUBY_FIX)
    except Exception as e:
        print(f"Failed to load Ruby fix engine: {e}")
    
    # Swift (comprehensive pattern-based)
    try:
        from .swift_fix import ENGINE as SWIFT_FIX; engines.append(SWIFT_FIX)
    except Exception as e:
        print(f"Failed to load Swift fix engine: {e}")
    
    # Kotlin (comprehensive pattern-based)
    try:
        from .kotlin_fix import ENGINE as KOTLIN_FIX; engines.append(KOTLIN_FIX)
    except Exception as e:
        print(f"Failed to load Kotlin fix engine: {e}")
    
    # Scala (comprehensive pattern-based)
    try:
        from .scala_fix import ENGINE as SCALA_FIX; engines.append(SCALA_FIX)
    except Exception as e:
        print(f"Failed to load Scala fix engine: {e}")
    
    # Dart (comprehensive pattern-based)
    try:
        from .dart_fix import ENGINE as DART_FIX; engines.append(DART_FIX)
    except Exception as e:
        print(f"Failed to load Dart fix engine: {e}")
    
    # Lua (comprehensive pattern-based)
    try:
        from .lua_fix import ENGINE as LUA_FIX; engines.append(LUA_FIX)
    except Exception as e:
        print(f"Failed to load Lua fix engine: {e}")
    
    # Perl (comprehensive pattern-based)
    try:
        from .perl_fix import ENGINE as PERL_FIX; engines.append(PERL_FIX)
    except Exception as e:
        print(f"Failed to load Perl fix engine: {e}")
    
    # Bash (comprehensive pattern-based)
    try:
        from .bash_fix import ENGINE as BASH_FIX; engines.append(BASH_FIX)
    except Exception as e:
        print(f"Failed to load Bash fix engine: {e}")
    
    # PowerShell (comprehensive pattern-based)
    try:
        from .powershell_fix import ENGINE as POWERSHELL_FIX; engines.append(POWERSHELL_FIX)
    except Exception as e:
        print(f"Failed to load PowerShell fix engine: {e}")
    
    # SQL (comprehensive pattern-based)
    try:
        from .sql_fix import ENGINE as SQL_FIX; engines.append(SQL_FIX)
    except Exception as e:
        print(f"Failed to load SQL fix engine: {e}")
    
    # R (comprehensive pattern-based)
    try:
        from .r_fix import ENGINE as R_FIX; engines.append(R_FIX)
    except Exception as e:
        print(f"Failed to load R fix engine: {e}")
    
    # Objective-C (comprehensive pattern-based)
    try:
        from .objc_fix import ENGINE as OBJC_FIX; engines.append(OBJC_FIX)
    except Exception as e:
        print(f"Failed to load Objective-C fix engine: {e}")
    
    # MATLAB (comprehensive pattern-based)
    try:
        from .matlab_fix import ENGINE as MATLAB_FIX; engines.append(MATLAB_FIX)
    except Exception as e:
        print(f"Failed to load MATLAB fix engine: {e}")
    
    # VB.NET (comprehensive pattern-based)
    try:
        from .vbnet_fix import ENGINE as VBNET_FIX; engines.append(VBNET_FIX)
    except Exception as e:
        print(f"Failed to load VB.NET fix engine: {e}")
    
    # Haskell (comprehensive pattern-based)
    try:
        from .haskell_fix import ENGINE as HASKELL_FIX; engines.append(HASKELL_FIX)
    except Exception as e:
        print(f"Failed to load Haskell fix engine: {e}")
    
    # OCaml (comprehensive pattern-based)
    try:
        from .ocaml_fix import ENGINE as OCAML_FIX; engines.append(OCAML_FIX)
    except Exception as e:
        print(f"Failed to load OCaml fix engine: {e}")
    
    # F# (comprehensive pattern-based)
    try:
        from .fsharp_fix import ENGINE as FSHARP_FIX; engines.append(FSHARP_FIX)
    except Exception as e:
        print(f"Failed to load F# fix engine: {e}")
    
    # Elixir (comprehensive pattern-based)
    try:
        from .elixir_fix import ENGINE as ELIXIR_FIX; engines.append(ELIXIR_FIX)
    except Exception as e:
        print(f"Failed to load Elixir fix engine: {e}")
    
    # Clojure (comprehensive pattern-based)
    try:
        from .clojure_fix import ENGINE as CLOJURE_FIX; engines.append(CLOJURE_FIX)
    except Exception as e:
        print(f"Failed to load Clojure fix engine: {e}")
    
    # Erlang (comprehensive pattern-based)
    try:
        from .erlang_fix import ENGINE as ERLANG_FIX; engines.append(ERLANG_FIX)
    except Exception as e:
        print(f"Failed to load Erlang fix engine: {e}")
    
    # Groovy (comprehensive pattern-based)
    try:
        from .groovy_fix import ENGINE as GROOVY_FIX; engines.append(GROOVY_FIX)
    except Exception as e:
        print(f"Failed to load Groovy fix engine: {e}")
    
    # Nim (comprehensive pattern-based)
    try:
        from .nim_fix import ENGINE as NIM_FIX; engines.append(NIM_FIX)
    except Exception as e:
        print(f"Failed to load Nim fix engine: {e}")
    
    # Crystal (comprehensive pattern-based)
    try:
        from .crystal_fix import ENGINE as CRYSTAL_FIX; engines.append(CRYSTAL_FIX)
    except Exception as e:
        print(f"Failed to load Crystal fix engine: {e}")
    
    # Advanced AI-powered repair engines
    try:
        from .llm_fix import ENGINE as LLM_FIX; engines.append(LLM_FIX)
    except Exception as e:
        print(f"Failed to load LLM fix engine: {e}")
    
    try:
        from .semantic_fix import ENGINE as SEMANTIC_FIX; engines.append(SEMANTIC_FIX)
    except Exception as e:
        print(f"Failed to load Semantic fix engine: {e}")
    
    try:
        from .multi_agent_fix import ENGINE as MULTI_AGENT_FIX; engines.append(MULTI_AGENT_FIX)
    except Exception as e:
        print(f"Failed to load Multi-Agent fix engine: {e}")
    
    try:
        from .learning_fix import ENGINE as LEARNING_FIX; engines.append(LEARNING_FIX)
    except Exception as e:
        print(f"Failed to load Learning fix engine: {e}")
    
    # Comprehensive repair engine (100% fix coverage)
    try:
        from .comprehensive_fix import ENGINE as COMPREHENSIVE_FIX; engines.append(COMPREHENSIVE_FIX)
    except Exception as e:
        print(f"Failed to load Comprehensive fix engine: {e}")
    
    # Generic patterns (for all other languages)
    try:
        from .generic_patterns import ENGINE as GENERIC_FIX; engines.append(GENERIC_FIX)
    except Exception as e:
        print(f"Failed to load Generic fix engine: {e}")
    
    return engines
