import requests

url = "http://localhost:8080/2015-03-31/functions/function/invocations"

event = {
    "url": "https://images.unsplash.com/photo-1714143136367-7bb68f3f0669?fm=jpg&q=60&w=3000&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Nnx8Ymx1ZSUyMGplYW5zfGVufDB8fDB8fHww"
}

response = requests.post(url, json=event).json()

print(response)
