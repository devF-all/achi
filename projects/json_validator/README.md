# JSON Validator

A small command-line tool that checks JSON syntax using Python's standard
library. It accepts a file path or reads from standard input.

## Usage

```bash
python -m projects.json_validator.json_validator data.json
cat data.json | python -m projects.json_validator.json_validator
python -m unittest projects.json_validator.test_json_validator
```

The command exits with status 0 for valid JSON, 1 for invalid JSON, and 2
when the input file cannot be read.
