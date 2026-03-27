# Cloud-Based Data Pipeline Automation

An end-to-end ETL pipeline that ingests multi-format streaming media datasets, unifies them under a common schema, and outputs columnar Parquet files — designed for integration with cloud data workflows (AWS S3, Glue, Athena).

## Overview

This project builds a data integration pipeline that consolidates streaming catalog data from Netflix, Amazon Prime, and Hulu into a single unified dataset. It handles heterogeneous input formats (CSV, JSON, XML), normalizes them to a common schema, and writes the output as Parquet for efficient downstream querying.

The pipeline is structured for cloud deployment: the Parquet output is compatible with AWS Glue crawlers and queryable via Amazon Athena, and the workflow can be orchestrated with cron-based scheduling on EC2.

## Architecture

```
Netflix  (CSV) ──┐
                  ├──> StreamingDataLoader ──> UnifySchema ──> unified_data.parquet
Amazon   (JSON) ──┤         (load_data.py)    (unify_schema.py)
Hulu     (XML) ──┘
```

**ETL Stages:**

1. **Extract** — Load each source dataset in its native format (CSV via pandas, JSON as line-delimited JSONL, XML via ElementTree)
2. **Transform** — Reindex all DataFrames to a canonical 8-column schema, fill missing fields with `None`, and enforce column types
3. **Load** — Concatenate all sources and write to Parquet using PyArrow

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.9+ |
| Data Processing | pandas, NumPy |
| Storage Format | Apache Parquet (PyArrow, fastparquet) |
| Input Formats | CSV, JSON (JSONL), XML |
| CI/CD | GitHub Actions |
| Cloud Target | AWS S3, Glue, Athena, EC2, CloudFormation |

## Project Structure

```
lab-2-Anvithanm/
├── src/
│   ├── main.py              # Pipeline entry point — orchestrates load, transform, save
│   ├── load_data.py         # StreamingDataLoader — handles CSV, JSON, XML ingestion
│   ├── unify_schema.py      # UnifySchema — normalizes DataFrames to common schema
│   └── data/                # Source datasets (Netflix, Amazon Prime, Hulu)
├── test/
│   ├── test_load.py         # Unit tests for loading, unification, and output integrity
│   └── test_data/           # Disney+ test fixtures (CSV, JSON, XML)
├── output/
│   └── unified_data.parquet # Pipeline output
├── .github/workflows/
│   └── test.yml             # CI — runs tests on push/PR to main
└── requirements.txt
```

## Unified Schema

All sources are normalized to the following 8-column schema:

| Column | Type | Description |
|---|---|---|
| `type` | str | Movie or TV Show |
| `title` | str | Title of the content |
| `director` | str | Director name(s) |
| `cast` | str | Cast members |
| `country` | str | Country of origin |
| `release_year` | int | Year of release |
| `rating` | str | Content rating (PG, TV-MA, etc.) |
| `duration` | str | Runtime or number of seasons |

## Getting Started

### Prerequisites

- Python 3.9+

### Installation

```bash
git clone https://github.com/AnvithaNM/lab-2-Anvithanm.git
cd lab-2-Anvithanm
pip install -r requirements.txt
```

### Run the Pipeline

```bash
python -m src.main
```

Output is written to `output/unified_data.parquet`.

### Run Tests

```bash
python -m unittest discover -s test
```

The test suite validates:
- CSV, JSON, and XML loading
- Schema unification correctness
- Record count integrity (no data loss)
- Parquet output creation and readability

## Cloud Integration

This pipeline is designed to slot into an AWS data workflow:

- **S3** — Store input datasets and Parquet output
- **AWS Glue** — Crawl the Parquet output and run ETL jobs for further transformation
- **Amazon Athena** — Query the unified dataset directly from S3 using SQL
- **EC2 + Cron** — Schedule hourly pipeline execution
- **CloudFormation** — Provision infrastructure (S3 buckets, IAM roles, Glue jobs) as code
- **IAM** — Scoped roles for Glue, Athena, and S3 access control

## CI/CD

GitHub Actions runs the full test suite on every push and pull request to `main`. See [.github/workflows/test.yml](.github/workflows/test.yml).

## License

Licensed under the [GNU Affero General Public License v3.0](LICENSE).
