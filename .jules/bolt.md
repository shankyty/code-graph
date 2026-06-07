
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-07 - Optimizing Python tree-sitter node queries
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, methods in a class body). Also, `QueryCursor.captures()` does not guarantee deterministic order.
**Action:** Use direct `node.children` iteration for simple, direct child extraction to save query initialization and traversal overhead. When `QueryCursor` is necessary for deeply nested captures (like classes), explicitly sort the captures by `node.start_byte` to guarantee deterministic output.
