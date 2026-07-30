import ollama
from prompt import SQL_PROMPT

def generate_sql(question):

    prompt = SQL_PROMPT.format(question=question)

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    sql = response["message"]["content"].strip()

    # Remove markdown if the model still returns it
    sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql

