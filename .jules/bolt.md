
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-19 - Optimize JavaParser structural extraction
**Learning:** In the Python `tree-sitter` bindings, compiling queries and resolving captures via `QueryCursor` introduces significant overhead compared to direct structural traversal. When looking for direct children of a specific node (e.g., packages or imports at the root level, or methods within a class body), iterating directly over `node.children` and filtering by `child.type` is substantially faster (~30% parsing speedup) because it avoids string-based query parsing and the dictionary overhead of the captures dictionary.
**Action:** When extracting direct structural children of a known parent node type in tree-sitter Python bindings, prefer iterating over `node.children` directly rather than using `QueryCursor` captures. Save `QueryCursor` for complex, deeply nested searches (like finding all classes in a file).
