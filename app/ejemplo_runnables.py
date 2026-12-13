from langchain_core.runnables import RunnableLambda

step1 = RunnableLambda(lambda x: f"Numero {x}")


def duplicate_text(text: str) -> list[str]:
    return [text] * 2


step2 = RunnableLambda(duplicate_text)

chain = step1 | step2

result = chain.invoke(43)

print(result)
