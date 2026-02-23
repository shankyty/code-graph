
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-02-14 - Redundant Computation in Loops
**Learning:** Pre-computing derived values (like short names from full import paths) outside of loops can yield significant performance gains, especially when the inner loop runs frequently (e.g., for every method in a file).
**Action:** Look for operations inside loops that depend only on loop-invariant data and hoist them out.
