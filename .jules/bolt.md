
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-15 - Fast Bracket Parsing in Python Strings
**Learning:** Extracting balanced brackets or nested structures from large strings via character-by-character iteration in Python is very slow (O(N) operation with high constant overhead). A much faster approach is using `str.find()`, but simply calling it inside a while loop without caching pointers results in O(N²) worst-case performance as `find()` rescans unchanged parts of the string.
**Action:** When extracting balanced structures, always use `str.find()` with cached `next_open` and `next_close` pointers. Only update a pointer when advancing past its corresponding character, ensuring true O(N) performance with drastically lower constant overhead.
