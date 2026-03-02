
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - [Optimize Java import short-name parsing]
**Learning:** The previous implementation repeatedly split import strings `imp.split('.')[-1]` for *every method* within a class during the `_parse_method_node` phase. In files with numerous methods and imports, this created an O(M * I) operation count of expensive string manipulations.
**Action:** Pre-compute a list of `(full_import, short_name)` tuples exactly once per file in the initial `parse` method. Then, pass this pre-computed list down through the call stack (`_extract_classes` -> `_parse_class_node` -> `_extract_methods` -> `_parse_method_node`) and iterate over the tuples to locate matching short names. This significantly reduces overall CPU time.
