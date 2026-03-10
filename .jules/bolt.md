
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Optimize import extraction in JavaParser
**Learning:** In the `JavaParser` class, `_parse_method_node` checks which imports are used within the method body by string matching. Previously, it iterated over `file_imports`, calculated the `short_name` using `imp.split('.')[-1]`, and checked if the short name appeared in the method code. This resulted in redundant string splitting operations for every import across every method in a file (O(I * M) string splits). Pre-computing these `(import_full, short_name)` tuples once per class body and passing the tuples significantly reduces execution time.
**Action:** When performing repeated checks or transformations within loops that iterate over methods or nodes, look for opportunities to pre-compute invariant values at a higher level (like the class or file level) and pass them down.
