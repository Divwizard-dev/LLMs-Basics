import os
import groq

api_key=os.environment.get("GROQ_API_KEY")

client=groq.Groq(api_key=api_key)

chat_completion=client.chat.completions.create(
    messages=[
        {
            "role":"user",
            "content":"History of Burj khalifa",
            
        }
        
    ],
    model="llama-3.1-8b-instant"
    
)

print(chat_completion.choices[0].message.content)