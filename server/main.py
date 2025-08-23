from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, StreamingResponse
from typing import List, Dict
from server.models import ReviewResult, ReviewMetrics, Issue
from server.engines.python_ast import analyze_python_file
from server.engines.patterns import analyze_text
from server.engines.js_ts import ENGINE as JS_TS_ENGINE
from server.engines.csharp import ENGINE as CS_ENGINE
from server.engines.java import ENGINE as JAVA_ENGINE
from server.engines.c_cpp import ENGINE as C_CPP_ENGINE
from server.engines.go import ENGINE as GO_ENGINE
from server.engines.rust import ENGINE as RUST_ENGINE
from server.engines.php import ENGINE as PHP_ENGINE
from server.engines.ruby import ENGINE as RUBY_ENGINE
from server.engines.swift import ENGINE as SWIFT_ENGINE
from server.engines.kotlin import ENGINE as KOTLIN_ENGINE
from server.engines.scala import ENGINE as SCALA_ENGINE
from server.engines.objc import ENGINE as OBJC_ENGINE
from server.engines.dart import ENGINE as DART_ENGINE
from server.engines.lua import ENGINE as LUA_ENGINE
from server.engines.perl import ENGINE as PERL_ENGINE
from server.engines.r_lang import ENGINE as R_ENGINE
from server.engines.matlab import ENGINE as MATLAB_ENGINE
from server.engines.shell_bash import ENGINE as BASH_ENGINE
from server.engines.powershell import ENGINE as POWERSHELL_ENGINE
from server.engines.sql_lang import ENGINE as SQL_ENGINE
from server.engines.registry_extra import ENGINES as EXTRA_ENGINES
from server.llm import enrich_with_llm
from server.repair.registry import get_repair_engines
from server.utils.diff import unified_diff
from server.utils.zipper import make_zip

app = FastAPI(title="AI Code Reviewer")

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

ENGINE_REGISTRY = [
    JS_TS_ENGINE,
    CS_ENGINE,
    JAVA_ENGINE,
    C_CPP_ENGINE,
    GO_ENGINE,
    RUST_ENGINE,
    PHP_ENGINE,
    RUBY_ENGINE,
    SWIFT_ENGINE,
    KOTLIN_ENGINE,
    SCALA_ENGINE,
    OBJC_ENGINE,
    DART_ENGINE,
    LUA_ENGINE,
    PERL_ENGINE,
    R_ENGINE,
    MATLAB_ENGINE,
    BASH_ENGINE,
    POWERSHELL_ENGINE,
    SQL_ENGINE,
    # Python engine is handled separately via analyze_python_file (keep existing)
]

# Add extra engines from registry
for eng in EXTRA_ENGINES:
    if eng not in ENGINE_REGISTRY:
        ENGINE_REGISTRY.append(eng)

def _ext(path: str) -> str:
    import os
    return os.path.splitext(path)[1].lower()

def _read_text(b: bytes) -> str:
    try:
        return b.decode("utf-8")
    except UnicodeDecodeError:
        return b.decode("latin-1", errors="ignore")

@app.post("/api/review")
async def review(files: List[UploadFile] = File(...)):
    all_issues = []
    total_functions = 0
    complexities = []
    source_map = {}

    for f in files:
        name = f.filename or "unknown"
        content = await f.read()
        text = _read_text(content)
        source_map[name] = text

        ext = _ext(name)
        lang = SUPPORTED_EXT.get(ext)

        # Pattern checks (any text)
        all_issues.extend(analyze_text(name, text))

        # Language-specific AST checks
        if lang == "python":
            issues, metrics, _tags = analyze_python_file(name, text)
            all_issues.extend(issues)
            total_functions += metrics["functions"]
            complexities.append(metrics["complexity"])
        
        # Dispatch to language engines (non-Python)
        for eng in ENGINE_REGISTRY:
            if ext in eng.extensions:
                eng_issues, eng_metrics = eng.analyze(name, text)
                all_issues.extend(eng_issues)
                total_functions += int(eng_metrics.get("functions", 0))
                if "complexity" in eng_metrics:
                    complexities.append(float(eng_metrics["complexity"]))
                break  # stop after first matching engine

    # LLM enrichment (placeholder)
    tests = enrich_with_llm(all_issues, source_map)

    avg_complexity = float(sum(complexities) / len(complexities)) if complexities else 0.0
    result = ReviewResult(
        issues=all_issues,
        tests=tests,
        metrics=ReviewMetrics(files=len(files), functions=total_functions, avgComplexity=avg_complexity)
    )
    return JSONResponse(result.model_dump())

@app.post("/api/repair")
async def repair(files: List[UploadFile] = File(...)):
    # Build a simple in-memory source map
    source_map: Dict[str, str] = {}
    for f in files:
        name = f.filename or "unknown"
        content = await f.read()
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError:
            text = content.decode("latin-1", errors="ignore")
        source_map[name] = text

    # Run a quick review to gather issues (reuse existing analyzers)
    all_issues: Dict[str, List[Issue]] = {k: [] for k in source_map}
    total_functions = 0
    complexities = []

    # Reuse your pattern + language dispatch already in /api/review
    for name, text in source_map.items():
        ext = _ext(name)
        # global patterns
        all_issues[name].extend(analyze_text(name, text))
        # python
        if SUPPORTED_EXT.get(ext) == "python":
            issues, metrics, _ = analyze_python_file(name, text)
            all_issues[name].extend(issues)
            total_functions += metrics["functions"]; complexities.append(metrics["complexity"])
        else:
            handled = False
            for eng in ENGINE_REGISTRY:
                if ext in getattr(eng, "extensions", tuple()):
                    eng_issues, eng_metrics = eng.analyze(name, text)
                    all_issues[name].extend(eng_issues)
                    total_functions += int(eng_metrics.get("functions", 0))
                    if "complexity" in eng_metrics: complexities.append(float(eng_metrics["complexity"]))
                    handled = True
                    break

    # Enhanced Repair pass with AI-powered engines
    patched_files: Dict[str, str] = {}
    diffs: Dict[str, str] = {}
    applied_by_file: Dict[str, List[str]] = {}

    repair_engines = get_repair_engines()
    
    # Categorize engines by type - Comprehensive engine gets highest priority
    comprehensive_engines = []
    language_engines = []
    advanced_engines = []
    generic_engines = []
    
    for engine in repair_engines:
        if "COMPREHENSIVE" in str(type(engine)):
            comprehensive_engines.append(engine)
        elif engine.language == "generic":
            if "LLM" in str(type(engine)) or "SEMANTIC" in str(type(engine)) or "MULTI_AGENT" in str(type(engine)) or "LEARNING" in str(type(engine)):
                advanced_engines.append(engine)
            else:
                generic_engines.append(engine)
        else:
            language_engines.append(engine)
    
    for name, text in source_map.items():
        ext = _ext(name)
        patched = text
        applied_rules: List[str] = []
        
        # Step 1: Apply comprehensive repair engine FIRST (100% fix coverage)
        for r_eng in comprehensive_engines:
            rr = r_eng.repair(name, patched, all_issues.get(name, []))
            if rr.applied_fixes:
                applied_rules.extend(rr.applied_fixes)
            patched = rr.patched_text
        
        # Step 2: Apply language-specific pattern-based engines
        for r_eng in language_engines:
            if ext in getattr(r_eng, "extensions", tuple()):
                rr = r_eng.repair(name, patched, all_issues.get(name, []))
                if rr.applied_fixes:
                    applied_rules.extend(rr.applied_fixes)
                patched = rr.patched_text
        
        # Step 3: Apply advanced AI-powered engines
        for r_eng in advanced_engines:
            rr = r_eng.repair(name, patched, all_issues.get(name, []))
            if rr.applied_fixes:
                applied_rules.extend(rr.applied_fixes)
            patched = rr.patched_text
        
        # Step 4: Apply generic pattern-based engines as fallback
        for r_eng in generic_engines:
            rr = r_eng.repair(name, patched, all_issues.get(name, []))
            if rr.applied_fixes:
                applied_rules.extend(rr.applied_fixes)
            patched = rr.patched_text
        
        patched_files[name] = patched
        diffs[name] = unified_diff(text, patched, name)
        applied_by_file[name] = applied_rules

    # Bundle ZIP
    blob = make_zip(patched_files)
    headers = {"Content-Disposition": "attachment; filename=repaired.zip"}
    meta = {
        "applied": applied_by_file,
        "diffs": {k: (v[:50000] if len(v) > 50000 else v) for k, v in diffs.items()},  # truncate huge diffs
        "metrics": {"files": len(source_map), "functions": total_functions, "avgComplexity": (sum(complexities)/len(complexities)) if complexities else 0.0},
    }
    # Return JSON metadata + zip bytes (as separate keys)
    return JSONResponse({"zip_base64": blob.hex(), "meta": meta})
