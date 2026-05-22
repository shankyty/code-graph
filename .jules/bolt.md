
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-22 - Optimize JavaParser direct AST child extraction
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, or methods in a class body).
**Action:** Use direct `node.children` iteration when the target nodes are known to be immediate children of the parent node, rather than relying on `QueryCursor` which incurs overhead.
