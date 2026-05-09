
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Optimize tree-sitter AST extraction
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster (around 10x) than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, or methods in a class body).
**Action:** Use direct AST child iteration (`node.children`) instead of `QueryCursor` for extracting direct structural elements to improve parsing performance. Reserve `QueryCursor` for extracting deeply nested elements or complex patterns (like classes).
