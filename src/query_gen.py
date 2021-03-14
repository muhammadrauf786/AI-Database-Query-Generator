"""
Day 015 - AI Database Query Generator
src/query_gen.py

Uses OpenAI to generate SQL queries from natural language and schemas.
"""

import os
import sys
import json
import openai
from dotenv import load_dotenv

load_dotenv()

class QueryGenerator:
    def __init__(self, dialect: str):
        self.dialect = dialect
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            print("Error: OPENAI_API_KEY not set.")
            sys.exit(1)
        self.client = openai.OpenAI(api_key=key)

    def generate(self, question: str, schema_context: str) -> dict:
        """
        Calls OpenAI and requests a JSON response containing 'sql' and 'explanation'.
        """
        system_prompt = (
            f"You are an expert Database Administrator. You write highly optimized {self.dialect.upper()} SQL queries.\n"
            "You will be given the database schema and a natural language question.\n"
            "Return a JSON object with exactly two keys:\n"
            '  "sql": The raw SQL query string.\n'
            '  "explanation": A 2-sentence explanation of how the query works.\n'
            "Ensure the output is strictly valid JSON."
        )
        
        user_prompt = f"SCHEMA:\n{schema_context}\n\nQUESTION:\n{question}"
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1,
                max_tokens=500,
                response_format={ "type": "json_object" }
            )
            
            raw_response = response.choices[0].message.content.strip()
            return json.loads(raw_response)
        except json.JSONDecodeError:
            print("⚠️ Error: AI failed to return valid JSON.")
            sys.exit(1)
        except Exception as e:
            print(f"⚠️ OpenAI API Error: {e}")
            sys.exit(1)
