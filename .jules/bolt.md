
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-03-07 - Optimize used_imports detection by pre-computing short names
**Learning:** `JavaParser._parse_method_node` checks whether each import from the file is used within the method by searching for its short name. Previously, it repeatedly called `imp.split('.')[-1]` for every import, *for every single method parsed*. This O(M * I) overhead (M methods, I imports) created an easily measurable bottleneck.
**Action:** Pre-compute the list of `(full_import, short_name)` tuples once per class and pass this list to the method parser, reducing splits to O(I).
