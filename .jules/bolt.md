
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-02-03 - Recursive Caching for Directory Traversal
**Learning:** Iterative directory traversal only caches the starting path. Using recursion with `@lru_cache` caches every intermediate parent directory, significantly reducing `os.path.exists` calls for deep, shared directory structures.
**Action:** Use recursive implementations for "find parent" logic to maximize cache hits.
