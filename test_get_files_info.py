from functions.get_files_info import get_files_info
def run_tests():
    print("Result for current directory:")
    x1 = get_files_info("calculator", ".")
    print(x1)
    print()

    print("Result for 'pkg' directory:")
    x2 = get_files_info("calculator", "pkg")
    print(x2)
    print()

    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print()

    print("Result for '../' directory")
    print(get_files_info("calculator", "../"))
    print()


if __name__ == "__main__":
    run_tests()