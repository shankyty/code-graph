
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-07-07 - Avoid QueryCursor for simple AST iterations
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, or methods in a class body).
**Action:** Use direct `.children` iteration instead of `QueryCursor` for extracting top-level or direct children (like package, import, and methods) from AST nodes to save initialization overhead and improve parsing speed.
