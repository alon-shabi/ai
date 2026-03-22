from functions.get_file_content import get_file_content

def main():
    lorem_content = get_file_content("calculator", "lorem.txt")
    print("lorem.txt content length:", len(lorem_content))
    print("Truncation message present:", '[...File "lorem.txt" truncated at 10000 characters]' in lorem_content)
    print()

    print("main.py content preview:")
    print(get_file_content("calculator", "main.py")[:200])
    print()

    print("pkg/calculator.py content preview:")
    print(get_file_content("calculator", "pkg/calculator.py")[:1000])

    print("Attempt /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("Attempt non-existent file:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print()

if __name__ == "__main__":
    main()
