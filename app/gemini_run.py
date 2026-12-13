from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen", temperature=0.7)

pregunta = "en que año llego el ser humano a la luna por primera vez?"
print("Pregunta: ", pregunta)

respuesta = llm.invoke(pregunta)

print("respuesta del modelo: ", respuesta.content)
