
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-04-12 - [Python Tree-sitter AST Iteration vs QueryCursor]
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, classes, and methods in a class body).
**Action:** When extracting direct nested structures from tree-sitter AST nodes, use direct child iteration instead of `QueryCursor` to optimize parsing performance.
