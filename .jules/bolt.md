
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - Fast balanced bracket parsing and direct AST iteration
**Learning:**
1. Using `str.find()` to leap directly to relevant characters for parsing balanced blocks is significantly faster (O(1) effective jump vs O(N) iteration) than character-by-character iteration. This avoids O(N²) slowdowns when parsing large configuration files (like Bazel BUILD files).
2. In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body, or top-level imports/packages).
**Action:** When parsing balanced brackets in large strings, maintain pointers for tracking depth and use `str.find()` to leap directly to the next bracket. Use direct child iteration `node.children` over `QueryCursor` for direct AST structural child searches.
