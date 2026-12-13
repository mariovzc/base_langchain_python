from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

chat = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \n nombre del usuario: {nombre} \n Asistente:",
)

chain = plantilla | chat

resultado = chain.invoke({"nombre": "mario"})

print(resultado.content)
