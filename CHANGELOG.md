# Changelog

All notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[semantic versioning](https://semver.org/).

## [Unreleased]

### Fixed

- `str()` of an error whose message is not a string (`KGSpinError(None)`) raised `TypeError`; it now renders the
  message as the builtin `Exception` does.

### Added

- A CI workflow runs the tests on every push to `main` and every pull request.

## [0.1.1] - 2026-12-12

### Added

- Published on PyPI: `pip install kgspin-errors`.
- Release workflow: a `v*` tag builds the sdist and wheel, checks them with
  `twine check --strict`, uploads to TestPyPI, and uploads to PyPI after
  manual approval. Uploads use PyPI trusted publishing; no API tokens are
  stored.
- Project links (source, changelog, issues) in the package metadata.
- This changelog.

### Changed

- README, CONTRIBUTING and SECURITY describe installing from PyPI instead
  of from a git tag. README links are absolute so they work on the PyPI
  project page.

No code changes: the exception classes are the same as in 0.1.0.

## [0.1.0] - 2026-12-08

### Added

- First public release: `KGSpinError` and the typed exception classes in
  the `bundle`, `extraction`, `llm`, `plugins`, `preprocessing` and
  `tuning` modules.

[0.1.1]: https://github.com/KGSpin/kgspin-errors/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/KGSpin/kgspin-errors/releases/tag/v0.1.0
