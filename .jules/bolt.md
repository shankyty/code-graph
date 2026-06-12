
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-12 - Optimize tree-sitter AST traversal for structural children
**Learning:** In Python `tree-sitter` bindings, using `QueryCursor` (and `captures`) adds significant overhead when extracting structural children that are direct descendants of a node (e.g., packages, imports as children of root; methods as children of class body).
**Action:** Iterate directly over `node.children` and match against `child.type` instead of using `QueryCursor` when searching for direct structural children, while preserving `QueryCursor` for complex, deeply-nested extractions (e.g., classes).
