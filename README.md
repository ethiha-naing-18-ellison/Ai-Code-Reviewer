# AI Code Reviewer

A static code analysis tool that uses AST parsing and pattern matching to identify potential issues in Python code, with a modern React frontend.

## Features

- **Multi-Language Support**: Python, JavaScript/TypeScript, C#, Java, C/C++, Go, Rust, PHP, and Ruby
- **Python AST Analysis**: Deep analysis with unused variables/imports, broad exception handlers, mutable default arguments, and nested loops
- **Security Pattern Detection**: Identifies dangerous patterns like `eval()`, `exec()`, hardcoded secrets, weak hashing, and SQL injection risks across all languages
- **Performance Analysis**: Detects nested loops, DOM queries in loops, buffer overflows, and other performance issues
- **Code Quality Checks**: Language-specific best practices and code smells
- **Memory Safety**: Detects memory leaks, unsafe operations, and improper resource management
- **Complexity Metrics**: Calculates McCabe-like complexity scores
- **Modern Web UI**: React + TypeScript frontend with file upload, issue filtering, and display
- **No Code Execution**: Pure static analysis - never executes user code

## Project Structure

```
/server          # FastAPI backend
  /engines       # Analysis engines
    python_ast.py # Python AST analysis
    patterns.py   # Regex pattern matching
  llm.py         # LLM enrichment (placeholder)
  main.py        # FastAPI app
  models.py      # Pydantic models
  requirements.txt

/web             # React frontend
  /src
    /components  # React components
    /pages       # Page components
    api.ts       # API client
    main.tsx     # App entry point
  index.html
  package.json
```

## Setup

### Backend

1. Install Python dependencies:
```bash
pip install -r server/requirements.txt
```

2. Start the FastAPI server:
```bash
uvicorn server.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000` with interactive docs at `http://localhost:8000/docs`.

### Frontend

1. Install Node.js dependencies:
```bash
cd web
npm install
```

2. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173` with API proxy configured.

## Usage

1. Open the web interface at `http://localhost:5173`
2. Select one or more Python files to upload
3. Click "Review" to analyze the code
4. View detected issues, metrics, and suggestions

## API Endpoints

- `POST /api/review` - Upload files for analysis
  - Accepts multiple files via FormData
  - Returns JSON with issues, metrics, and test suggestions

## Analysis Rules

### Python (.py)
- **AST Analysis**: Unused variables/imports, broad exception handlers, mutable default arguments, nested loops
- **Security**: `eval()`, `exec()`, `pickle.loads()`, hardcoded secrets, MD5 usage, SQL injection

### JavaScript/TypeScript (.js, .jsx, .ts, .tsx)
- **Security**: `eval()`, `Function` constructor, `innerHTML`, `document.write`, unvalidated redirects
- **Performance**: DOM queries in loops, nested loops
- **Quality**: `var` usage, `any` types, weak equality (`==`), broad catch blocks

### C# (.cs)
- **Security**: SQL concatenation, MD5 usage, non-cryptographic Random, hardcoded secrets
- **Performance**: Nested loops
- **Quality**: Empty catch blocks, catching base Exception, missing `using` statements, `async void`

### Java (.java)
- **Security**: SQL concatenation, MD5 usage, hardcoded secrets
- **Performance**: Nested loops
- **Quality**: Empty catch blocks, catching base Exception, excessive `System.out.println`

### C/C++ (.c, .cpp, .h, .hpp)
- **Security**: Buffer overflows (strcpy, strcat, sprintf), unsafe functions, hardcoded secrets
- **Memory**: Memory leaks, improper malloc/free usage, NULL pointer checks
- **Performance**: Nested loops, strlen in loops
- **Quality**: Magic numbers, goto statements, broad exception handling

### Go (.go)
- **Security**: SQL injection, command injection, unsafe pointers, weak random
- **Performance**: Slice append without capacity, nested loops, goroutine leaks
- **Quality**: Error ignoring, unused imports, panic usage, global variables

### Rust (.rs)
- **Security**: Unsafe blocks, unwrap/expect panics, unchecked operations
- **Memory**: Unnecessary clones, mutable borrows, inefficient allocations
- **Performance**: Nested loops, Vec/String without capacity
- **Quality**: Magic numbers, debug prints, suppressed warnings

### PHP (.php, .phtml)
- **Security**: SQL injection, XSS, eval/exec, weak hashing, dynamic includes
- **Performance**: Nested loops, foreach with references
- **Quality**: Error suppression, empty catch blocks, global variables

### Ruby (.rb, .erb)
- **Security**: eval, system/exec, backticks, SQL injection, XSS
- **Performance**: N+1 queries, nested loops, string concatenation
- **Quality**: Broad rescue, magic numbers, global variables, debug prints

## Next Steps

- [ ] Add real LLM integration for explanations and test generation
- [ ] Generate pytest files for detected functions
- [ ] Add unified diff patches for automatic fixes
- [ ] Extend to JavaScript/TypeScript and C#
- [ ] Export reports in Markdown/JSON format
