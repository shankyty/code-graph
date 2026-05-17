
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-17 - Fast tree-sitter AST traversal in Python
**Learning:** Iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., package, import declarations on the root node, or method declarations in a class body) in Python `tree-sitter` bindings. Also `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for extracting the last segment.
**Action:** Always prefer direct children iteration over queries when extracting shallow/direct AST children, and use `str.rpartition('.')[-1]` when possible for simple suffix extraction.
