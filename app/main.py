from validators import url


def is_valid_url(address: str) -> bool:
    if not isinstance(address, str):
        return False

    return url(address.strip()) is True

def main():
    address = input("Enter a URL to check if valid: ")

    if is_valid_url(address):
        print("The URL is valid!")
    else:
        print("The URL is invalid.")


if __name__ == "__main__":
    main()