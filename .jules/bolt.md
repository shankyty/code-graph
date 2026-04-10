
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-02-14 - Direct AST Iteration vs QueryCursor
**Learning:** Iterating directly over `node.children` and checking `child.type` is significantly faster (>50% improvement) than using `tree-sitter`'s `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body).
**Action:** Prefer direct child iteration over query compilation and cursor execution when extracting known, top-level or direct child elements in ASTs.
