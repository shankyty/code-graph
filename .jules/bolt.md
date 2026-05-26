
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-26 - Direct AST Iteration for Performance
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster (up to ~37x) than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body, imports, or package declarations). `QueryCursor` is only necessary when searching for deeply nested nodes like inner classes.
**Action:** Use direct `node.children` iteration instead of `QueryCursor` whenever extracting direct children in the AST to minimize Python binding overhead.
