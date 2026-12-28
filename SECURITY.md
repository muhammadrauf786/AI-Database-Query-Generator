# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: schema text and questions are sent to the model provider with no preview or redaction. Generated SQL is not parsed, classified or checked against the schema, and destructive statements are printed and can be copied to the clipboard. The tool never executes SQL, but never paste its output into production without review.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
