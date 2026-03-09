
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-02-19 - Avoid redundant split operations in nested loops
**Learning:** During parsing, the short names for imports were computed for every method by splitting the import string `short_name = imp.split('.')[-1]`. In classes with many methods and imports, this causes significant performance degradation as `split('.')` is redundant and expensive. Precomputing a list of `(full_import, short_name)` tuples at the class level and passing it to the method-parsing loop optimizes this operation from `O(methods * imports * splits)` to `O(imports * splits) + O(methods * imports)`.
**Action:** When working with nested loops that involve data transformation from the outer loop variables, ensure the data is precomputed outside the loop to avoid redundant operations.
