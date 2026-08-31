from flask import Flask, redirect
import string
import random
import threading

app = Flask(__name__)

urls = {}

def generate_short_code():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(6))

@app.route("/<short_code>")
def redirect_url(short_code):
    if short_code in urls:
        return redirect(urls[short_code])

    return "Short URL not found.", 404

def start_server():
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)

def shorten_url():
    original_url = input("Enter the URL: ").strip()

    if not original_url:
        print("URL cannot be empty.")
        return

    if not original_url.startswith(("http://", "https://")):
        original_url = "https://" + original_url

    short_code = generate_short_code()

    while short_code in urls:
        short_code = generate_short_code()

    urls[short_code] = original_url

    print(f"Short code: {short_code}")
    print(f"Short URL: http://127.0.0.1:5000/{short_code}")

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
        print(f"http://127.0.0.1:5000/{short_code} -> {original_url}")

    print("-" * 60)

def main():
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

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
