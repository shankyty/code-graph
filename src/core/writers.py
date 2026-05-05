import json
import os
from src.core.interfaces import Writer, Chunk
from typing import List

class JSONWriter(Writer):
    def _chunk_to_dict(self, chunk: Chunk) -> dict:
        """Custom recursive conversion to dict to avoid dataclasses.asdict overhead on nested structures"""
        return {
            "id": chunk.id,
            "file_path": chunk.file_path,
            "language": chunk.language,
            "kind": chunk.kind,
            "code": chunk.code,
            "metadata": chunk.metadata,
            "package": chunk.package,
            "extends": chunk.extends,
            "implements": chunk.implements,
            "imports": chunk.imports,
            "dependencies": [{"name": d.name, "version": d.version, "type": d.type} for d in chunk.dependencies] if chunk.dependencies else [],
            "signature": chunk.signature,
            "is_override": chunk.is_override,
            "parent_id": chunk.parent_id,
            "children": [self._chunk_to_dict(c) for c in chunk.children] if chunk.children else []
        }

    def write(self, chunks: List[Chunk], output_path: str) -> None:
        # output_path is treated as a root directory
        base_dir = os.path.abspath(output_path)
        os.makedirs(base_dir, exist_ok=True)

        for chunk in chunks:
            # Construct filename: <base_dir>/<rel_path>.json
            # Remove leading ./ or / from chunk.file_path to ensure relative join
            rel_path = chunk.file_path.lstrip(os.sep)
            if rel_path.startswith('.' + os.sep):
                rel_path = rel_path[2:]

            dest_path = os.path.join(base_dir, rel_path + ".json")

            # Ensure parent dirs exist
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)

            with open(dest_path, 'w', encoding='utf-8') as f:
                json.dump(self._chunk_to_dict(chunk), f, indent=2)

class TextWriter(Writer):
    def write(self, chunks: List[Chunk], output_path: str) -> None:
        base_dir = os.path.abspath(output_path)
        os.makedirs(base_dir, exist_ok=True)

        for chunk in chunks:
            rel_path = chunk.file_path.lstrip(os.sep)
            if rel_path.startswith('.' + os.sep):
                rel_path = rel_path[2:]

            dest_path = os.path.join(base_dir, rel_path + ".txt")
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)

            with open(dest_path, 'w', encoding='utf-8') as f:
                self._write_chunk(f, chunk)

    def _write_chunk(self, f, chunk, indent=0):
        prefix = "  " * indent
        f.write(f"{prefix}--- {chunk.kind.upper()} {chunk.id} ---\n")
        f.write(f"{prefix}Language: {chunk.language}\n")

        if chunk.package:
            f.write(f"{prefix}Package: {chunk.package}\n")

        if chunk.imports:
            f.write(f"{prefix}Imports:\n")
            for imp in chunk.imports:
                f.write(f"{prefix}  {imp}\n")

        if chunk.dependencies:
            f.write(f"{prefix}Dependencies:\n")
            for dep in chunk.dependencies:
                ver = f":{dep.version}" if dep.version else ""
                f.write(f"{prefix}  {dep.name}{ver} ({dep.type})\n")

        if chunk.metadata:
            f.write(f"{prefix}Metadata: {chunk.metadata}\n")

        if chunk.code:
            f.write(f"{prefix}Code:\n")
            # Indent code block
            for line in chunk.code.splitlines():
                f.write(f"{prefix}  {line}\n")
            f.write("\n")

        if chunk.children:
            f.write(f"{prefix}Children:\n")
            for child in chunk.children:
                self._write_chunk(f, child, indent + 1)

        f.write(f"{prefix}--- END {chunk.kind.upper()} ---\n\n")
