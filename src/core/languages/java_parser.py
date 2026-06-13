import tree_sitter_java
from tree_sitter import Language, Parser as TSParser, Query, QueryCursor, Node
from src.core.interfaces import Parser, ParsedResult, ClassNode, MethodNode
from typing import List, Optional

class JavaParser(Parser):
    def __init__(self):
        try:
            self.language = Language(tree_sitter_java.language())
            self.parser = TSParser(self.language)

            # Pre-compile queries
            self.class_query = Query(self.language, "(class_declaration) @class")

        except Exception as e:
            print(f"Error loading Java language: {e}")
            raise e

    def parse(self, file_content: bytes, file_path: str) -> ParsedResult:
        tree = self.parser.parse(file_content)
        root = tree.root_node

        imports = []
        package = ""
        for child in root.children:
            if child.type == 'package_declaration':
                package = file_content[child.start_byte:child.end_byte].decode('utf-8', errors='replace').replace('package ', '').replace(';', '').strip()
            elif child.type == 'import_declaration':
                imports.append(file_content[child.start_byte:child.end_byte].decode('utf-8', errors='replace').replace('import ', '').replace(';', '').strip())

        classes = self._extract_classes(root, file_content, imports, package)
        code_str = file_content.decode('utf-8', errors='replace')

        return ParsedResult(code=code_str, imports=imports, classes=classes)

    def _extract_classes(self, root_node: Node, file_content: bytes, file_imports: List[str], package: str) -> List[ClassNode]:
        classes = []
        cursor = QueryCursor(self.class_query)
        captures = cursor.captures(root_node)

        if 'class' in captures:
            nodes = captures['class']
            if isinstance(nodes, list):
                nodes.sort(key=lambda n: n.start_byte)
            for node in nodes:
                classes.append(self._parse_class_node(node, file_content, file_imports, package))

        return classes

    def _parse_class_node(self, node: Node, file_content: bytes, file_imports: List[str], package: str) -> ClassNode:
        name_node = node.child_by_field_name('name')
        name = file_content[name_node.start_byte:name_node.end_byte].decode('utf-8', errors='replace') if name_node else "Anonymous"

        # Extends
        superclass_node = node.child_by_field_name('superclass')
        superclass = None
        if superclass_node:
            superclass = file_content[superclass_node.start_byte:superclass_node.end_byte].decode('utf-8', errors='replace').replace('extends ', '').strip()

        # Implements
        interfaces_node = node.child_by_field_name('interfaces')
        implements_list = []
        if interfaces_node:
            text = file_content[interfaces_node.start_byte:interfaces_node.end_byte].decode('utf-8', errors='replace')
            # text like "implements A, B"
            parts = text.replace('implements ', '').split(',')
            implements_list = [p.strip() for p in parts]

        # Annotations
        annotations = []
        modifiers_node = node.child_by_field_name('modifiers')
        if not modifiers_node:
             for child in node.children:
                 if child.type == 'modifiers':
                     modifiers_node = child
                     break

        if modifiers_node:
            for child in modifiers_node.children:
                if 'annotation' in child.type:
                     annotations.append(file_content[child.start_byte:child.end_byte].decode('utf-8', errors='replace'))

        # Methods
        body_node = node.child_by_field_name('body')
        methods = []
        if body_node:
            methods = self._extract_methods(body_node, file_content, file_imports)

        class_code = file_content[node.start_byte:node.end_byte].decode('utf-8', errors='replace')

        return ClassNode(
            name=name,
            code=class_code,
            start_point=node.start_point,
            end_point=node.end_point,
            package=package,
            extends=superclass,
            implements=implements_list,
            methods=methods,
            annotations=annotations
        )

    def _extract_methods(self, class_body_node: Node, file_content: bytes, file_imports: List[str]) -> List[MethodNode]:
        methods = []
        for child in class_body_node.children:
            if child.type == 'method_declaration':
                methods.append(self._parse_method_node(child, file_content, file_imports))
        return methods

    def _parse_method_node(self, node: Node, file_content: bytes, file_imports: List[str]) -> MethodNode:
        name_node = node.child_by_field_name('name')
        name = file_content[name_node.start_byte:name_node.end_byte].decode('utf-8', errors='replace') if name_node else "unknown"

        body_node = node.child_by_field_name('body')
        if body_node:
            signature = file_content[node.start_byte:body_node.start_byte].decode('utf-8', errors='replace').strip()
        else:
            signature = file_content[node.start_byte:node.end_byte].decode('utf-8', errors='replace').strip()

        annotations = []
        is_override = False
        modifiers_node = node.child_by_field_name('modifiers')
        if not modifiers_node:
             for child in node.children:
                 if child.type == 'modifiers':
                     modifiers_node = child
                     break

        if modifiers_node:
            for child in modifiers_node.children:
                if 'annotation' in child.type:
                    anno_text = file_content[child.start_byte:child.end_byte].decode('utf-8', errors='replace')
                    annotations.append(anno_text)
                    if 'Override' in anno_text:
                        is_override = True

        used_imports = []
        method_code = file_content[node.start_byte:node.end_byte].decode('utf-8', errors='replace')
        for imp in file_imports:
            short_name = imp.rpartition('.')[-1]
            if short_name in method_code:
                 used_imports.append(imp)

        return MethodNode(
            name=name,
            signature=signature,
            code=method_code,
            start_point=node.start_point,
            end_point=node.end_point,
            used_imports=used_imports,
            is_override=is_override,
            annotations=annotations
        )
