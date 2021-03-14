# Product Requirements Document (PRD)

**Project Title:** Day 015 - AI Database Query Generator
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Data Analysts, Backend Developers, Non-Technical PMs.

## 1. Executive Summary & Objective
The "AI Database Query Generator" translates natural language into complex SQL queries. The user provides a schema definition (as a JSON file or raw DDL string) and a plain English question (e.g., "Find the top 5 users who made the most purchases in 2023"). The tool outputs the exact SQL required for Postgres, MySQL, or SQLite.

## 2. Core Features & Capabilities
- **Schema Context:** Reads a `schema.json` or `.sql` file to understand the table structures, foreign keys, and column types.
- **Dialect Specific:** Allows the user to specify `--dialect postgres` so the AI uses the correct syntax (e.g., `LIMIT` vs `TOP`).
- **Explanation Output:** Not only provides the SQL but also outputs a 2-sentence explanation of *how* the query works (e.g., "This uses a LEFT JOIN on the users table...").
- **Clipboard Integration:** Optionally copies the generated query directly to the OS clipboard.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Object-Oriented (SchemaManager class, QueryGenerator class).
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pyperclip` (for clipboard).

### 3.1 Required Directory Structure
```text
Day_015_AI_Database_Query_Generator/
├── Day_015_AI_Database_Query_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── schema_manager.py
│   ├── query_gen.py
│   └── cli.py
└── tests/
    ├── __init__.py
    └── test_schema.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Engineering" style. Includes sample JSON schemas in the documentation.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init DB Query Generator repo`.
  - **Commit 2:** Message: `Add schema parsing logic from JSON/SQL files`.
  - **Commit 3:** Message: `Add OpenAI integration for dialect-specific SQL generation`.
  - **Commit 4:** Message: `Add pyperclip for clipboard support`.

## 5. Security & Edge Cases
- **SQL Injection Awareness:** The tool only *generates* SQL, it does not execute it. However, it must explicitly warn the user not to execute AI-generated queries blindly on production databases without review.
- **Context Limits:** Very large database schemas (hundreds of tables) will crash the LLM context limit. The script should only send table schemas relevant to the query based on keyword matching, or truncate the schema.
