# AI Database Query Generator: English to SQL, Honest Limits

A small Python sketch: point it at a JSON or SQL schema file, ask a question in plain English, choose Postgres, MySQL, SQLite or SQL Server, and receive generated SQL plus a short explanation, optionally copied to the clipboard. It never executes the query. Read the limits before trusting a draft.

Write-up with honest limits: https://muhammadrauf.com/ai-database-query-generator-english-to-sql/

## Honest scope

- Credit: generation only with no database execution, a clear review warning, validated dialect choices, JSON schema minification, low temperature, JSON object mode, honest missing-file and missing-key exits, and clipboard failure reported instead of crashing.
- The question is ignored during context building, verified. The whole schema is sent until a 12,000 character cut slices it mid-table, verified. No relevant-table ranking or omitted-table report exists.
- Any readable file is accepted as a schema, including an environment file, verified. Invalid JSON falls back to raw text silently, verified. An empty schema still proceeds to generation, verified. A directory path crashes uncaught, verified.
- The reply is trusted word for word. A destructive statement, extra keys, numeric sql, null explanation, missing explanation, empty strings and a top-level list all pass the generator, verified.
- Dialect is a prompt word only. No SQL parser, read-versus-write classification, table or column existence check, or dialect grammar validation exists.
- Schema and question text reach the prompt unfenced, verified. Internal schema architecture is uploaded to the model provider with no preview or redaction.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Database-Query-Generator.git
cd AI-Database-Query-Generator
pip install -r requirements.txt
python -m src.cli --schema schema.sql --question "top 5 customers by purchases last year" --dialect postgres
```

Set OPENAI_API_KEY in the environment or a local .env file. Schema text and the question are sent to the model provider. Never paste a generated query into production without reading it, checking the tables exist, and confirming whether it reads or writes.

## Testing

Checked 28 December 2026. All six Python files compile. Behaviour exercised with invented schema files and stubbed model and environment libraries: question ignored during context building, 12,000 character truncation mid-table, invalid JSON raw fallback, environment file accepted as schema, empty schema passed onward, directory crash, destructive statement accepted verbatim, wrong reply types accepted, missing explanation accepted, top-level list reply accepted by the generator, unfenced prompt text, and missing key, invalid JSON and empty reply content exits. The suite was not run as a suite because pytest and the runtime libraries are not installed in the check environment. No live model call, real database or real schema was touched.

## Build order

1. Parse schema into tables and relationships, rank relevance, report omitted tables.
2. Validate input files, refuse empty schemas, preview before upload, fence prompt data.
3. Validate reply shape and types, check truncation, reject list or prose replies.
4. Parse SQL per dialect, classify read versus write, check tables and columns exist.
5. Fixture database tests with known answers, stubbed model replies in unit tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
