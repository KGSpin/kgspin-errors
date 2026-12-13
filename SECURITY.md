# Security policy

## Reporting a vulnerability

Please report security issues privately to **security@kgspin.pro**. Do not open a public
issue, pull request or discussion for a suspected vulnerability.

Include, where you can:
- the affected repository and the commit hash or tag;
- what the issue is and what an attacker could do with it;
- steps to reproduce, or a proof of concept;
- whether you believe it is already public.

What happens next:
1. We acknowledge your report.
2. We confirm or rule out the issue and tell you which.
3. If confirmed, we prepare a fix, agree a disclosure date with you, and credit you in the release notes unless you
   ask us not to.

Please give us a reasonable chance to fix the issue before you disclose it.

## Supported versions

This package is published on PyPI as `kgspin-errors`; each PyPI release matches a git tag of the form
`v<version>`. Security fixes are made in the latest release only; older releases are not patched.

| version | supported |
|---|---|
| latest release | yes |
| older releases | no |
| untagged commits | no |

## Scope

This package contains exception classes only. It has no runtime dependencies, downloads nothing, reads no files and
opens no network connections. In scope: the code in this repository at a supported tag. One point worth knowing:
`str(err)` includes the `context` dict passed to the constructor, so do not put secrets or personal data in
`context` if your logs are not protected accordingly.
