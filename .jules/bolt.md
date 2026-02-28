
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-15 - JavaParser import parsing optimization
**Learning:** Pre-allocating `QueryCursor` does not yield significant performance gains. However, eliminating redundant string splits for imports inside the inner hot loop (`_parse_method_node`) by pre-computing short names drastically reduces time complexity, yielding significant performance gains.
**Action:** When working with nested loops processing trees or ASTs, move common derivations or invariant string manipulations to the outer scope before passing data down to the recursion/iteration level.
