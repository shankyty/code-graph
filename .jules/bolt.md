
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-04-14 - Tree-Sitter Python Binding Performance
**Learning:** In the Python bindings for `tree-sitter`, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body).
**Action:** Default to AST traversal (`node.children`) for shallow, direct-child extractions instead of compiling and executing queries via `QueryCursor`.
