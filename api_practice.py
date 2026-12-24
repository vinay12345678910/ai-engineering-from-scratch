import json

request_body = {
    "model": "example-model",
    "max_tokens": 256,
    "messages": [
        {
            "role": "user",
            "content": "what is machine learning ?"
        }
    ]
}

json_data = json.dumps(request_body)

print(json_data)
print(type(json_data))

python_data = json.loads(json_data)

print(python_data)
print(type(python_data))

print(python_data["messages"][0]["content"])
