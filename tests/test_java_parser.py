import unittest
from src.core.languages.java_parser import JavaParser

class TestJavaParser(unittest.TestCase):
    def test_parse_simple_java(self):
        parser = JavaParser()
        code = b"""
        package com.example;
        import java.util.List;
        import java.io.File;

        public class Test {
            public static void main(String[] args) {
                System.out.println("Hello");
            }

            @Override
            public String toString() {
                return "Test";
            }
        }
        """
        result = parser.parse(code, "Test.java")

        # Test imports
        self.assertIn("java.util.List", result.imports)
        self.assertIn("java.io.File", result.imports)
        self.assertEqual(len(result.imports), 2)

        # Test classes
        self.assertEqual(len(result.classes), 1)
        cls = result.classes[0]
        self.assertEqual(cls.name, "Test")
        self.assertEqual(cls.package, "com.example")

        # Test methods
        self.assertEqual(len(cls.methods), 2)
        methods = {m.name: m for m in cls.methods}
        self.assertIn("main", methods)
        self.assertIn("toString", methods)

        self.assertTrue(methods["toString"].is_override)
        self.assertIn("@Override", methods["toString"].annotations[0])

    def test_used_imports(self):
        parser = JavaParser()
        code = b"""
        package com.example;
        import java.util.List;
        import java.io.File;
        import java.util.ArrayList;

        public class Test {
            public void testMethod() {
                List<String> list = new ArrayList<>();
                File f = new File("test.txt");
            }

            public void anotherMethod() {
                // No imports used here
                int x = 1;
            }
        }
        """
        result = parser.parse(code, "Test.java")

        cls = result.classes[0]
        methods = {m.name: m for m in cls.methods}

        test_method = methods["testMethod"]
        self.assertIn("java.util.List", test_method.used_imports)
        self.assertIn("java.io.File", test_method.used_imports)
        self.assertIn("java.util.ArrayList", test_method.used_imports)
        self.assertEqual(len(test_method.used_imports), 3)

        another_method = methods["anotherMethod"]
        self.assertEqual(len(another_method.used_imports), 0)

if __name__ == '__main__':
    unittest.main()
