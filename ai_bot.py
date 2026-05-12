import webbrowser

print("Hello! I'm your AI bot. What is your name?")
name = input().strip()
print(f"Nice to meet you, {name}!")

print("which website do you want to open? (e.g., google, youtube, wikipedia)")

site_name = input().strip().lower() 

url = f"https://www.{site_name}.com"

print(f"Opening {url} now...")
webbrowser.open(url)

print(f"It was   nice chatting with you, {name}! Have a great day!")