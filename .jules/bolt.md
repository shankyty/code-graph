## YYYY-MM-DD - [Title]
**Learning:** [Insight]
**Action:** [Application]

## 2024-05-24 - File Read Optimization
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Bazel BUILD File Parsing Bottleneck
**Learning:** Parsing extremely large dependency lists in Bazel `BUILD` files via regex and character-by-character bracket matching in Python is disproportionately slow compared to the highly optimized C implementation of `str.find()`. Using a python while loop with character indexing `char = content[i]` is severely constrained by interpreter overhead on large strings.
**Action:** Whenever iterating characters to find delimiters or brackets in large files, use `str.find()` to jump directly to the next character of interest.
