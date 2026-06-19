
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-19 - Optimize JavaParser tree-sitter node extraction
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body or imports/packages at the file root). Additionally, when extracting short names from Java imports, using `str.rpartition('.')[-1]` avoids creating intermediate list objects and is slightly faster than `str.split('.')[-1]`.
**Action:** When extracting direct children (where the parent node is already known and the depth is 1), use direct list iteration (`node.children`) instead of `tree-sitter` queries to avoid query initialization and capture overhead. Use `rpartition` for single-character substring splits when only the last element is needed.
