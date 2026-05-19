
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-14 - Optimize tree-sitter AST direct child traversal
**Learning:** In the Python `tree-sitter` bindings, using `QueryCursor` to extract direct structural children (like methods in a class body or imports at the root) is significantly slower than iterating directly over `node.children` and checking `child.type`.
**Action:** Use direct AST child iteration (`node.children`) instead of `QueryCursor` and `captures` when searching for direct structural children to maximize parsing speed.
