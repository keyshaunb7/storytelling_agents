import ollama 
response = ollama.chat(
        model = "qwen3:4b",
        messages = [
            {
                "role":"user",
                "content":"Generate a short sci fi story."

            }

            ]




        )

print (response.message.content)
