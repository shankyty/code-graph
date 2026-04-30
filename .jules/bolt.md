
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Replacing dataclasses.asdict with custom dictionary conversion for JSON serialization
**Learning:** `dataclasses.asdict` does recursive deep copying and deep type checking, which introduces a ~10x performance bottleneck on deeply nested data structures like AST `Chunk`s during serialization.
**Action:** When serializing custom nested structures containing dataclasses, bypass `asdict` and implement a simple, explicit recursive dictionary mapping function for better performance.
