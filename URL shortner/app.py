import string
import random

urls = {}

def generate_short_code():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(6))

def shorten_url():
    original_url = input("Enter the URL: ").strip()

    if not original_url:
        print("URL cannot be empty.")
        return

    short_code = generate_short_code()

    while short_code in urls:
        short_code = generate_short_code()

    urls[short_code] = original_url

    print(f"Short URL: https://short.ly/{short_code}")

def retrieve_url():
    short_code = input("Enter the short code: ").strip()

    if short_code in urls:
        print(f"Original URL: {urls[short_code]}")
    else:
        print("Short URL not found.")

def view_urls():
    if not urls:
        print("No URLs have been shortened.")
        return

    print("\nShortened URLs")
    print("-" * 60)

    for short_code, original_url in urls.items():
        print(f"https://short.ly/{short_code} -> {original_url}")

    print("-" * 60)

def main():
    while True:
        print("\nURL Shortener")
        print("1. Shorten URL")
        print("2. Retrieve Original URL")
        print("3. View All URLs")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            shorten_url()
        elif choice == "2":
            retrieve_url()
        elif choice == "3":
            view_urls()
        elif choice == "4":
            print("Thank you for using URL Shortener.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
