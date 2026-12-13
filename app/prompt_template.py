from langchain_core.prompts import PromptTemplate

template = """
Eres un experto en marketing. Sugiere un eslogan creativo para un producto {producto}
"""
prompt = PromptTemplate(template=template, variables=["producto"])


prompt_lleno = prompt.format(producto="zapatos nike")
print(prompt_lleno)
