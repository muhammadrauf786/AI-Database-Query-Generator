"""
Day 015 - AI Database Query Generator
src/schema_manager.py

Handles reading and basic parsing of schema files to provide context to the LLM.
"""

import json
from pathlib import Path

class SchemaManager:
    def __init__(self, schema_path: Path):
        self.schema_path = schema_path
        self.raw_schema = ""
        self._load_schema()

    def _load_schema(self):
        if not self.schema_path.exists():
            raise FileNotFoundError(f"Schema file not found: {self.schema_path}")
            
        content = self.schema_path.read_text(encoding="utf-8")
        
        # If it's JSON, we could try to minify it to save tokens
        if self.schema_path.suffix.lower() == ".json":
            try:
                parsed = json.loads(content)
                self.raw_schema = json.dumps(parsed, separators=(',', ':'))
            except json.JSONDecodeError:
                self.raw_schema = content # fallback
        else:
            self.raw_schema = content

    def get_context(self, question: str = "") -> str:
        """
        Returns the schema. 
        In a more advanced setup, this would keyword match against `question` 
        to only return relevant tables and prevent context limits.
        """
        # Fallback simplistic truncation for very large files
        max_chars = 12000
        if len(self.raw_schema) > max_chars:
            return self.raw_schema[:max_chars] + "\n...[TRUNCATED]"
        return self.raw_schema
