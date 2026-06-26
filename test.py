from fs_tools import FileTools

print(FileTools.list_files("resumes"))

print("helllo world")

print(FileTools.read_file("resumes/john.txt"))

print("helllo world_1")

print(FileTools.search_in_file("resumes/john.txt", "Python"))

print("helllo world_2")

print(FileTools.write_file("output/test.txt", "Hello World"))