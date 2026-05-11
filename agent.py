from groq import Groq

import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def search_agent(document: str, question: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a smart search assistant. "
                    "Answer questions based only on the provided document. "
                    "Be concise and accurate."
                )
            },
            {
                "role": "user",
                "content": f"Document:\n{document}\n\nQuestion: {question}"
            }
        ]
    )
    return response.choices[0].message.content

sample_document = """
Quasiris Search Cloud (QSC) is an AI-powered search and analysis platform 
for online shops, portals and knowledge systems. It combines classic search, 
semantic search and Large Language Models (LLMs) to create powerful 
AI-powered user experiences.
"""

print("AI Search Agent Ready!\n")
print("Document loaded. Ask me anything about it.")
print("-" * 40)

while True:
    question = input("\nYour question (or 'quit' to exit): ")
    if question.lower() == 'quit':
        break
    answer = search_agent(sample_document, question)
    print(f"\nAnswer: {answer}")