
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-04-11 - Optimize JavaParser tree-sitter child iteration
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., classes in a file, methods in a class body).
**Action:** Use direct AST child iteration (`node.children`) instead of `tree-sitter` queries for extracting top-level structural elements when the depth is known (direct children) to improve parsing performance.
