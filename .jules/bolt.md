
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-06-02 - Optimize Tree-sitter Child Node Extraction
**Learning:** In the Python bindings for `tree-sitter`, iterating directly over `node.children` and checking `child.type` is significantly faster (>10x) than compiling a `Query` and using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body, imports/packages at the file root).
**Action:** Use direct `node.children` iteration instead of `QueryCursor` for extracting AST nodes that are known to be direct children of the current node.
