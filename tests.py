from functions.get_file_content import get_file_content


def test():
    result = get_file_content("calculator", "main.py")
    print("Content of the main.py file:")
    print(result)
    print("\n")

    result = get_file_content("calculator", "pkg/calculator.py")
    print("Content of the calculator.py file:")
    print(result)
    print("\n")

    result = get_file_content("calculator", "/bin/cat")
    print("Content of the /bin/cat file:")
    print(result)
    print("\n")

    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print("Content of the pkg/does_not_exist.py file:")
    print(result)
    print("\n")


if __name__ == "__main__":
    test()
