import unittest
from src.core.languages.java_parser import JavaParser

class TestJavaParserImports(unittest.TestCase):
    def test_used_imports(self):
        parser = JavaParser()
        code = b"""
        package com.example;
        import java.util.List;
        import java.util.ArrayList;
        import java.io.File;

        public class Test {
            public void method1() {
                List<String> l = new ArrayList<>();
            }

            public void method2() {
                File f = new File("a");
            }

            public void method3() {
                // No imports used
                int x = 1;
            }
        }
        """
        result = parser.parse(code, "Test.java")
        cls = result.classes[0]
        methods = {m.name: m for m in cls.methods}

        self.assertIn("java.util.List", methods["method1"].used_imports)
        self.assertIn("java.util.ArrayList", methods["method1"].used_imports)
        self.assertNotIn("java.io.File", methods["method1"].used_imports)

        self.assertIn("java.io.File", methods["method2"].used_imports)
        self.assertNotIn("java.util.List", methods["method2"].used_imports)

        self.assertEqual(len(methods["method3"].used_imports), 0)

if __name__ == '__main__':
    unittest.main()
