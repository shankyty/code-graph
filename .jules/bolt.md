
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-05 - [tree-sitter Node Extraction Optimization]
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster (~25% speedup in `JavaParser`) than compiling and executing a `QueryCursor` when searching for direct structural children (e.g., packages, imports, or methods within a class body).
**Action:** When extracting nodes that have a predictable, shallow structural position (direct children of a known node), use direct `node.children` iteration instead of `QueryCursor` queries. Reserve `QueryCursor` for deep or recursive searches.
