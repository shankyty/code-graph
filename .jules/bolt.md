
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-19 - Fast String Parsing with str.find()
**Learning:** Python character-by-character string iteration is slow due to interpreter overhead. For parsing matched brackets out of very large files, relying on `str.find()` with carefully managed pointers avoids string slicing while delivering a dramatic performance boost (orders of magnitude faster on MB+ strings) over the native character loop.
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance.
