
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - Avoid QueryCursor for Direct Child Iteration
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body, or imports in root node). QueryCursor introduces overhead and is best suited for complex, deeply nested queries.
**Action:** When extracting direct children of a specific type (e.g. methods of a class), prefer direct iteration over `node.children` instead of `QueryCursor`.
