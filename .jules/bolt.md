
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - Faster AST Traversal in Tree-Sitter
**Learning:** `QueryCursor` and its `captures` iteration is about ~10x slower than direct iteration over `node.children` and checking `child.type` for extracting direct structural children (like imports or methods in a class body).
**Action:** Use direct AST child iteration (`node.children`) instead of `QueryCursor` when searching for direct structural children in tree-sitter. Use `QueryCursor` only when full tree querying is required (e.g., extracting nested inner classes).
