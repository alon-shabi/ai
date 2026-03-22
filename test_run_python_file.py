from functions.run_python_file import run_python_file

def main():
    print("Running main.py without args:")
    print(run_python_file("calculator", "main.py"))
    print()

    print("Running main.py with args ['3 + 5']:")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()

    print("Running tests.py:")
    print(run_python_file("calculator", "tests.py"))
    print()

    print("Attempting to run ../main.py (should error):")
    print(run_python_file("calculator", "../main.py"))
    print()

    print("Attempting to run nonexistent.py (should error):")
    print(run_python_file("calculator", "nonexistent.py"))
    print()

    print("Attempting to run lorem.txt (should error):")
    print(run_python_file("calculator", "lorem.txt"))
    print()

if __name__ == "__main__":
    main()
