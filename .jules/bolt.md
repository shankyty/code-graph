
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-02-08 - Optimized Import Checking in JavaParser
**Learning:** Checking for used imports inside every method by repeatedly splitting import strings is redundant. Pre-calculating `(full_import, short_name)` tuples once per file reduces overhead significantly, especially for files with many methods and imports.
**Action:** Always look for operations inside loops that depend on loop-invariant data and hoist them out.
