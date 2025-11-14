import requests

nummer=input("Welke post wil je zien.\n")
posts = requests.get("http://localhost:3000/posts").json()
comments = requests.get("http://localhost:3000/comments").json()

for post in posts:
    if int(post["id"])==int(nummer):
        print(f"{post["title"]} {post["views"]}")
for comment in comments:
    if int(comment["id"])==int(nummer):
        print(f"{comment["text"]}")