# Architecture

This repository is evolving into a monorepo of independently installable Django packages.

- Each distribution lives under `packages/<distribution-name>`.
- Each package owns its pyproject.toml, source, tests and README.
- Core packages must not import optional business modules.
- Integrations are optional extras or separate adapter packages.
- Public APIs require tests, docs and changelog entries.
- Existing `toolkit/` modules remain during migration.

Initial packages: django-toolkit-core, django-toolkit-common and django-toolkit-auth. Initial support target: Python 3.11+ and Django 5.2; support must be verified in CI before release.
