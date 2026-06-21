
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-06-21 - Optimize JavaParser structural extraction
**Learning:** Iterating directly over `node.children` and checking `child.type` in Python `tree-sitter` bindings is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children like packages, imports, and methods.
**Action:** Use direct AST child iteration for direct structural children instead of pre-compiling queries and using QueryCursor.
