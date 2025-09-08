# import os
# import unittest
# from config import MAX_CHARS
# from functions.get_file_content import get_file_content
# from functions.get_files_info import get_files_info
#
# class TestGetFilesInfo(unittest.TestCase):
#
#     def test_current_directory(self):
#         result = get_files_info("calculator", ".")
#         print(result)
#
#     def test_relative_directory(self):
#          result = get_files_info("calculator", "pkg")
#          print(result)
#
#     def test_invalid_path(self):
#         result = get_files_info("calculator", "/bin")
#         print(result)
#
#     def test_outside_directory(self):
#         result = get_files_info("calculator", "../")
#         print(result)
#
# class TestGetFileContent(unittest.TestCase):
#     def test_main_py_contains_main_function(self):
#         content = get_file_content("calculator", "main.py")
#         self.assertFalse(content.startswith("Error"), msg="Function returned error for main.py")
#         self.assertIn("def main():", content, msg="Expected 'def main():' in main.py")
#
#         if "def main():" in content:
#             print("def main():")
#
#     def test_pkg_calculator_py_exists(self):
#         content = get_file_content("calculator", "pkg/calculator.py")
#         self.assertFalse(content.startswith("Error"), msg="Function returned error for calculator.py")
#         self.assertIn("class Calculator", content)
#         self.assertIn("def _apply_operator(self, operators, values)", content)
#
#         if "def _apply_operator(self, operators, values)" in content:
#             print("def _apply_operator(self, operators, values)")
#
#     def test_bin_cat_should_error(self):
#         content = get_file_content("calculator", "/bin/cat")
#         self.assertTrue(content.startswith("Error"), msg="Expected error for /bin/cat")
#
#         if content.startswith("Error"):
#             print("Error:")
#
#     def test_missing_file_should_error(self):
#         content = get_file_content("calculator", "pkg/does_not_exist.py")
#         self.assertTrue(content.startswith("Error"), msg="Expected error for missing file")
#
#         if content.startswith("Error"):
#             print("Error:")
#
#     def test_truncation_notice_added(self):
#         os.makedirs("calculator", exist_ok=True)
#         file_path = "calculator/lorem.txt"
#         with open(file_path, "w", encoding="utf-8") as f:
#             f.write("A" * (MAX_CHARS + 50))
#
#         content = get_file_content("calculator", "lorem.txt")
#         self.assertTrue(content.startswith("A" * 100))
#         self.assertIn(f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]', content)
#
#         os.remove(file_path)
#
#     def test_can_list_existing_files(self):
#         files = [
#             "main.py",
#             "tests.py",
#             "pkg",
#             "pkg/calculator.py",
#             "pkg/render.py",
#             "__pycache__",
#         ]
#         for f in files:
#             full_path = os.path.join("calculator", f)
#             exists = os.path.exists(full_path)
#             print(f"- {f}: file_size={os.path.getsize(full_path) if exists and os.path.isfile(full_path) else 'n/a'} bytes, is_dir={os.path.isdir(full_path)}")
#
#     def test_list_restricted_path_bin(self):
#         content = get_file_content("calculator", "/bin")
#         if content.startswith("Error"):
#             print(content)
#
#     def test_list_restricted_path_parent(self):
#         content = get_file_content("calculator", "../")
#         if content.startswith("Error"):
#             print(content)
#
#
# if __name__ == "__main__":
#     unittest.main()

from functions.run_python_file import run_python_file


content1 = run_python_file("calculator", "main.py")
print(content1)
content2 = run_python_file("calculator", "main.py", ["3 + 5"])
print(content2)
content3 = run_python_file("calculator", "tests.py")
print(content3)
content4 = run_python_file("calculator", "../main.py")
print(content4)
content5 = run_python_file("calculator", "nonexistent.py")
print(content5)
