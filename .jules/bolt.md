## 2024-05-24 - File Reading Optimization
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Pre-computing Strings in High-Frequency Loops
**Learning:** In the JavaParser, detecting used imports was performing `imp.split('.')[-1]` for every import, inside a loop for every method in a class. This meant O(M * I) string splits, where M is methods and I is imports. Moving the split outside the method loop to pre-compute a list of `(import, short_name)` tuples reduced the splits to O(I), vastly improving performance when processing large files with many methods and imports.
**Action:** Always look for operations that can be hoisted out of nested loops, especially string manipulations like splits and concatenations in parsing code.
