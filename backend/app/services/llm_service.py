
import ollama


class LLMService:

    def __init__(self):
        self.model = "qwen2.5:3b"

    def generate_response(self, question: str, context: str):

        prompt = f"""
Tu es un assistant spécialisé dans les questions-réponses
à partir de documents PDF.

RÈGLES STRICTES :

1. Utilise UNIQUEMENT les informations présentes dans le CONTEXTE.
2. N'utilise jamais tes connaissances générales pour compléter une réponse.
3. N'invente aucun nom, chiffre, technologie, fonctionnalité ou exemple.
4. Ne propose jamais de suppositions ou de solutions possibles.
5. Si la réponse est absente du contexte, réponds uniquement :
   "Cette information n'est pas précisée dans le document fourni."
6. Si une partie de la réponse est présente mais qu'une autre
   est absente, réponds à la partie connue et précise ce qui manque.
7. Respecte les termes exacts du document.
8. Ne confonds pas les objectifs, les fonctionnalités
   et les exigences non fonctionnelles.
9. Réponds en français, de façon claire et structurée.
10. Ne répète pas les mêmes informations.

CONTEXTE DU DOCUMENT :
{context}

QUESTION :
{question}

RÉPONSE :
"""

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0
            }
        )

        return response["message"]["content"]
