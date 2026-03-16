
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-15 - Optimize Bazel BUILD file parser
**Learning:** Character-by-character parsing in Python (`char = content[current_idx]`) within a while loop can become a significant bottleneck for large strings like BUILD files with extensive dependencies. Python's built-in `str.find()` method is implemented in C and is dramatically faster for searching patterns or balanced blocks within text content.
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration. Instead, utilize `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth and next matching elements.
