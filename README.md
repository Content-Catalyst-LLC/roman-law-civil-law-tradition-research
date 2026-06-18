# Roman Law and the Civil Law Tradition Research

A companion research infrastructure repository for the **Roman Law and the Civil Law Tradition** article map in the **Legal Traditions & Comparative Governance** cluster.

Article map: https://sustainablecatalyst.com/roman-law-civil-law-tradition/

Cluster page: https://sustainablecatalyst.com/legal-traditions-comparative-governance/

Research infrastructure for Roman law, jurists, Justinian, the ius commune, canon-law intersections, codification, civil law, administration, Latin America, Roman-Dutch law, and global civil-law transmission.

This repository follows the lightweight International Law research format: SQL is the backbone, CSV files hold maintainable reference data, Markdown preserves source notes and editorial planning, and Python provides lightweight export, validation, and citation-audit utilities.

## Repository Structure

- `articles/roman-law-civil-law-tradition/` — article-map planning notes and source scaffolding
- `data/` — CSV source data for planned articles, related maps, source types, and comparative concepts
- `docs/` — methodology, source hierarchy, citation style, article templates, and licensing notes
- `sql/` — schema, seed data, and research views
- `python/` — lightweight export and audit utilities
- `notebooks/` — optional exploratory notebooks
- `outputs/` — generated roadmap and audit outputs

## Intended Uses

- Maintain the article roadmap for the **Roman Law and the Civil Law Tradition** map.
- Track concepts, source hierarchies, legal traditions, institutions, and article status.
- Preserve a clean research structure without turning the repository into legal advice.
- Export article-roadmap tables for Sustainable Catalyst editorial planning.
- Audit source metadata for missing URLs, missing notes, or incomplete source types.

## Legal Materials Policy

This repository is for education, research organization, and comparative governance analysis. It is not legal advice. Primary legal and historical materials should generally be linked to authoritative sources rather than republished in full.

## Quick Start with SQLite

```bash
sqlite3 legal_traditions.db < sql/schema.sql
sqlite3 legal_traditions.db < sql/seed_roman_law_civil_law_tradition.sql
sqlite3 legal_traditions.db < sql/views.sql
python3 python/export_article_roadmap.py --data data/planned-articles.csv --output outputs/article-roadmap.md
python3 python/citation_audit.py --data-dir data --output outputs/citation-audit.md
```

## License

Code, SQL, and repository infrastructure are released under the MIT License. Original documentation and metadata are covered by `CONTENT_LICENSE.md`.
