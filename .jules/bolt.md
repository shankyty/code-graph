
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-15 - [JavaParser] Avoid redundant string splits in import usage detection
**Learning:** In `JavaParser._parse_method_node`, checking if an import is used involved splitting the full import string (e.g., `java.util.List` -> `List`) for every import, for every method parsed. In classes with many imports and methods, this O(M * I) operation where string splitting happens repeatedly creates a noticeable CPU bottleneck.
**Action:** Pre-compute the short names of imports once per class in `_extract_methods` and pass a list of tuples `(full_import, short_name)` down to the method parsing logic to eliminate redundant string manipulation.
