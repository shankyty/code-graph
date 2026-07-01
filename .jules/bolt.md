
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-07-01 - Optimize Tree-Sitter AST Traversal
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body).
**Action:** Use direct AST child iteration (`node.children`) for extracting packages, imports, and methods for better parsing performance, but continue using `tree-sitter` `QueryCursor` objects for extracting `classes` to ensure deeply nested inner classes are correctly captured.
