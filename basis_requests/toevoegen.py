import requests

nummer=input("Wat wil je doen.\n1. Een nieuwe post maken\n2. Een comment toevoegen aan een bestaande post\n")
posts = requests.get("http://localhost:3000/posts").json()
match (nummer):
    case "1":
        title=input("title?\n")
        views=input("views\n")
        data={"title":title, "views":int(views)}
        requests.post("http://localhost:3000/posts",json=data)
    case "2":
        id=input("Geef de id van de post: ")
        text=input("schrijf je comment: ")
        data={"text":text,"id":id}
        for post in posts:
            if post["id"]==id:
                requests.post("http://localhost:3000/comments",json=data)

    case _:
        print("keuze bestaat niet.")