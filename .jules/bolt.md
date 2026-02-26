
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-23 - [Pre-computing short names for import checks]
**Learning:** Repeatedly splitting strings (e.g., `import.split('.')[-1]`) inside a nested loop (methods within a class) creates unnecessary temporary objects and CPU overhead.
**Action:** Pre-compute derived values (like short names) once at the top level and pass them down to the inner loops, reducing complexity from O(N*M) to O(N).
