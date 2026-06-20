from functions.get_file_content import get_file_content


def run_tests():
    
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
    print()

    print("Result for 'main.py' file:")
    result2 = get_file_content("calculator", "main.py")
    print(result2)
    print()

    print("Result for 'pkg/calculator.py' file:")
    result3 = get_file_content("calculator", "pkg/calculator.py")
    print(result3)
    print()

    print("Result for '/bin/cat' file:")
    result4 = get_file_content("calculator", "/bin/cat")
    print(result4)
    print()

    print("Result for 'pkg/does_not_exist.py' file:")
    result5 = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result5)
    print()


if __name__ == "__main__":
    run_tests()