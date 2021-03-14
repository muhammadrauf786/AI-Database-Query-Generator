import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from schema_manager import SchemaManager

def test_schema_manager_json(tmp_path):
    schema_file = tmp_path / "schema.json"
    schema_file.write_text('{\n  "tables": ["users", "orders"]\n}')
    
    manager = SchemaManager(schema_file)
    context = manager.get_context()
    
    # Should be minified
    assert context == '{"tables":["users","orders"]}'

def test_schema_manager_sql(tmp_path):
    schema_file = tmp_path / "schema.sql"
    schema_file.write_text("CREATE TABLE users (id INT);")
    
    manager = SchemaManager(schema_file)
    context = manager.get_context()
    
    # Should be preserved exactly
    assert context == "CREATE TABLE users (id INT);"
