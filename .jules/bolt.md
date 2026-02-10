
## 2026-02-10 - [File Processing Optimization]
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-02-10 - [tree-sitter QueryCursor Optimization]
**Learning:** `tree-sitter`'s Python bindings (>=0.22.0) allow `QueryCursor` to be reused across parsing calls. However, in this specific binding, the `QueryCursor` constructor takes a `Query` object, meaning each cursor is bound to a specific query.
**Action:** Pre-allocate one `QueryCursor` per `Query` in the parser's `__init__` method and reuse them instead of creating new cursors for every file or node traversal. This reduces object allocation overhead.

## 2026-02-10 - [Java Import Checking Optimization]
**Learning:** Checking if a short class name (e.g. `List`) is used in a method body by splitting the full import string (e.g. `java.util.List`) inside the loop is redundant and inefficient ($O(M \times N)$ splits).
**Action:** Pre-calculate `(full_import, short_name)` tuples once per file and pass this structure down to method parsing logic. This avoids repeated string splitting inside the method loop.
