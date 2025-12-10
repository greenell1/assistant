import os

from groq import Groq

client = Groq(
    api_key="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"
    )

def ask_groq(prompt:str):

    response = client.chat.completions.create(
        messages=[
             {
                "role": "system",
                "content": "You are an AI who answers users' questions clearly and correctly."
            },
            
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="llama-3.3-70b-versatile",
    )

    print(response.choices[0].message.content)
    back = response.choices[0].message.content

    back = str(back)
    with open("response.txt", "w") as w:
        w.write(back)

ask_groq("Who is Burak Obama !")

# print(chat_completion.choices[0].message.content)

# chat_completion = client.chat.completions.create(

#     messages=[
#         {"role": "user",
         
#          "content": "Explain the importance of fast language models",
#         }
#     ],
#     model="llama-3.3-70b-versatile",

# )