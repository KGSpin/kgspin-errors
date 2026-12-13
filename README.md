# kgspin-errors

Typed exception classes shared by the kgspin packages. Each failure gets a
precise, catchable exception class instead of a generic `RuntimeError` or
`ValueError`.

## Scope

This package is intentionally tiny. It contains exception classes ONLY. No
business logic, no validators, no runtime helpers, and no runtime
dependencies. Each exception:

- Inherits from `kgspin_errors.KGSpinError` so consumers can `except KGSpinError`
  to catch the entire family.
- Accepts an optional `context: dict` kwarg for structured triage info.
- Lives in a topic module (`llm`, `preprocessing`, `bundle`, `extraction`,
  `plugins`, `tuning`).

## Install

Most users should install `kgspin`, which brings in this package with kgspin-core:

```bash
pip install kgspin
```

Install kgspin-errors on its own only when you have a reason: you need just the exception types, for example in a
library that raises or catches kgspin errors without running the engine.

```bash
pip install kgspin-errors
```

Python 3.10 or later. The package has no runtime dependencies.
Tested on macOS (Apple silicon); Linux and Windows should work but are not tested end to end.

For development, from a clone:

```bash
pip install -e ".[test]"
pytest
```

## Use

```python
from kgspin_errors import (
    KGSpinError,                # base — catch the whole family
    BundleLoadError,            # bundle.py
    PreprocessingError,         # preprocessing.py
    LLMCallError,               # llm.py
    LLMTimeoutError,            # llm.py, a subclass of LLMCallError
)

try:
    raise LLMTimeoutError("deadline exceeded", context={"deadline_ms": 30000})
except LLMCallError as e:
    print(e.context)            # {'deadline_ms': 30000}
except KGSpinError as e:
    # any other kgspin failure
    raise
```

Every constructor accepts `context: dict`, which is copied, exposed as
`err.context` and included in `str(err)`:

```python
err = BundleLoadError(
    "bundle 'foo.yaml' contains forbidden 'coreference' block",
    context={"path": "foo.yaml", "violation": "coreference_block_forbidden"},
)
print(err)
# bundle 'foo.yaml' contains forbidden 'coreference' block | context={'path': 'foo.yaml', 'violation': 'coreference_block_forbidden'}
```

Because `str(err)` includes the context, do not put secrets or personal data in
it.

## Why a separate package?

- **Dependency direction is one-way.** The kgspin packages depend on
  `kgspin-errors`; it depends on nothing. Any package can raise or catch these
  exceptions without pulling in another package's dependencies.
- **Versioning is independent.** The exception surface is small and stable.

## Licence

Licensed under the Apache License, Version 2.0. See [LICENSE](https://github.com/KGSpin/kgspin-errors/blob/main/LICENSE) and
[NOTICE](https://github.com/KGSpin/kgspin-errors/blob/main/NOTICE). Copyright 2026 Pireno, LLC.

## Changes

See [CHANGELOG.md](https://github.com/KGSpin/kgspin-errors/blob/main/CHANGELOG.md).

## Contact

- General questions: info@kgspin.pro
- Security issues: report privately to security@kgspin.pro (see
  [SECURITY.md](https://github.com/KGSpin/kgspin-errors/blob/main/SECURITY.md)); do not open a public issue.
- Contributing: see [CONTRIBUTING.md](https://github.com/KGSpin/kgspin-errors/blob/main/CONTRIBUTING.md) and
  [CODE_OF_CONDUCT.md](https://github.com/KGSpin/kgspin-errors/blob/main/CODE_OF_CONDUCT.md).
