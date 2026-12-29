
from app.services.llm_service import LLMService


def test_generate_response():

    llm = LLMService()

    question = "Qu'est-ce que Python ?"

    context = """
    Python est un langage de programmation polyvalent.
    Il est utilisé dans le développement web,
    l'intelligence artificielle et l'analyse de données.
    """

    response = llm.generate_response(
        question=question,
        context=context
    )

    print("\nRéponse de Qwen :")
    print(response)

    assert response
    assert len(response) > 10
