# achi

<p align="center">
  <strong>A growing collection of small, practical Python projects.</strong>
  <br />
  Built to learn by building — one useful tool at a time.
</p>

<p align="center">
  <a href="https://github.com/devF-all/achi/actions/workflows/markdown.yml"><img src="https://github.com/devF-all/achi/actions/workflows/markdown.yml/badge.svg" alt="Markdown quality" /></a>
  <img src="https://img.shields.io/badge/language-Python-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/status-learning%20in%20public-8A2BE2" alt="Learning in public" />
</p>

---

## What's inside?

| Project | What it does | Stack |
| --- | --- | --- |
| [JSON Validator](projects/json_validator/) | Checks JSON input and reports useful parse errors from the command line. | Python · Standard Library · unittest |

## Quick start

Clone the repository:

```bash
git clone https://github.com/devF-all/achi.git
cd achi
```

Run the JSON Validator with a file:

```bash
python -m projects.json_validator.json_validator path/to/data.json
```

Or pipe JSON through standard input:

```bash
echo '{"hello": "world"}' | python -m projects.json_validator.json_validator
```

Run the test suite:

```bash
python -m unittest discover -s projects -p 'test_*.py'
```

## Project principles

- **Small and focused:** each project solves a clear problem.
- **No unnecessary dependencies:** prefer Python's standard library when it fits.
- **Readable first:** straightforward code, useful errors, and practical examples.
- **Test what matters:** keep behavior verifiable as the collection grows.

## Repository map

```text
achi/
├── projects/
│   └── json_validator/
│       ├── json_validator.py
│       ├── test_json_validator.py
│       └── README.md
├── .github/
│   └── workflows/
│       └── markdown.yml
├── CONTRIBUTING.md
└── README.md
```

## Contributing

Ideas, bug reports, and focused improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## About

This repository is my hands-on Python learning space. It will evolve as I build, experiment, and improve.

<p align="center">
  <sub>Made with curiosity and Python 🐍</sub>
</p>
