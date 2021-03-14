"""
Day 015 - AI Database Query Generator
src/cli.py

CLI entry point using argparse. Connects schema reading, AI generation, and clipboard.
"""

import sys
import argparse
from pathlib import Path
import pyperclip

from .schema_manager import SchemaManager
from .query_gen import QueryGenerator

def main():
    parser = argparse.ArgumentParser(description="AI Database Query Generator")
    parser.add_argument("--schema", "-s", type=Path, required=True, help="Path to schema definition (.json or .sql)")
    parser.add_argument("--question", "-q", type=str, required=True, help="Natural language question to convert to SQL")
    parser.add_argument("--dialect", "-d", type=str, default="postgres", choices=["postgres", "mysql", "sqlite", "sqlserver"], help="SQL dialect (default: postgres)")
    parser.add_argument("--copy", "-c", action="store_true", help="Copy the generated SQL to clipboard")
    
    args = parser.parse_args()
    
    try:
        manager = SchemaManager(args.schema)
    except FileNotFoundError as e:
        print(f"❌ {e}")
        sys.exit(1)
        
    context = manager.get_context(args.question)
    
    generator = QueryGenerator(args.dialect)
    
    print(f"🤖 Generating {args.dialect.upper()} query...")
    result = generator.generate(args.question, context)
    
    sql = result.get("sql", "")
    explanation = result.get("explanation", "")
    
    print("\n" + "="*50)
    print(f"📝 GENERATED SQL ({args.dialect.upper()})")
    print("="*50)
    print(f"\n{sql}\n")
    print("="*50)
    print("💡 EXPLANATION:")
    print(explanation)
    print("="*50 + "\n")
    
    print("⚠️  SECURITY WARNING: Always review AI-generated queries before executing them on production databases.\n")
    
    if args.copy:
        try:
            pyperclip.copy(sql)
            print("📋 SQL copied to clipboard!")
        except Exception as e:
            print(f"⚠️ Failed to copy to clipboard (headless environment?): {e}")

if __name__ == "__main__":
    main()
