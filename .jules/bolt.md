
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Speed up Bazel BUILD file parsing with str.find()
**Learning:** The `BazelResolver._extract_balanced_block` function iterated character-by-character to extract `deps` blocks. This O(N) Python-level iteration is slow for large Bazel `BUILD` files where `deps` blocks can be very long.
**Action:** Replace character-by-character iteration with a `str.find()`-based approach, which leverages optimized C-level string search and significantly improves parsing performance.
