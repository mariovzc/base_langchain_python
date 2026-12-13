import pytest
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.runnables import RunnableLambda


class FakeChatModel(FakeListChatModel):
    """Modelo falso para tests: responde texto fijo y soporta salida estructurada."""

    structured: dict | None = None

    def with_structured_output(self, schema, **_):
        return RunnableLambda(lambda _: schema(**(self.structured or {})))


@pytest.fixture
def fake_llm():
    def factory(text: str = "respuesta", structured: dict | None = None) -> FakeChatModel:
        return FakeChatModel(responses=[text], structured=structured)

    return factory
