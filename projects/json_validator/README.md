# JSON Validator

A lightweight command-line JSON checker built with Python's standard library. Validate a JSON file or pipe data directly into the tool, then get a clear result and a useful parse-error location.

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/dependencies-zero-success" alt="Zero third-party dependencies" />
  <img src="https://img.shields.io/badge/tests-unittest-informational" alt="unittest" />
</p>

## Features

- Validate JSON from a file or standard input.
- Report invalid JSON with its line and column.
- Use predictable exit codes for scripts and automation.
- No third-party packages — only Python's standard library.

## Requirements

- Python 3.10 or newer.

## Getting started

Clone the repository and move into its directory:

```bash
git clone https://github.com/devF-all/achi.git
cd achi
```

## Usage

**Validate a file**

```bash
python -m projects.json_validator.json_validator data.json
```

**Validate standard input**

```bash
cat data.json | python -m projects.json_validator.json_validator
```

**Pipe a quick example**

```bash
echo '{"name": "Ada", "active": true}' | python -m projects.json_validator.json_validator
```

Expected output:

```text
Valid JSON
```

For invalid input, the tool prints an error to standard error, including the line and column:

```text
Invalid JSON: line 1, column 17: ...
```

## Exit codes

| Code | Meaning |
| ---: | --- |
| `0` | The input is valid JSON. |
| `1` | The input contains invalid JSON. |
| `2` | The input file could not be read. |

## Run tests

From the repository root:

```bash
python -m unittest projects.json_validator.test_json_validator
```

Or discover all project tests:

```bash
python -m unittest discover -s projects -p 'test_*.py'
```

## How it works

The `validate_json(source)` function uses Python's built-in `json.loads` parser and returns a pair: a boolean indicating validity and an optional human-readable error. The command-line entry point handles file input, standard input, terminal output, and exit status.

## Project structure

```text
json_validator/
├── __init__.py
├── json_validator.py
├── test_json_validator.py
└── README.md
```

## Part of achi

This is one project in [achi](https://github.com/devF-all/achi), a growing collection of practical Python experiments.
