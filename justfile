set shell := ["bash", "-cu"]

stubs := "pynbody-stubs"
python := ".venv/bin/python"

check: format-check lint basedpyright basedmypy ty pyrefly

ready:
    just format
    just check

format:
    .venv/bin/ruff check --fix {{stubs}}
    .venv/bin/ruff format {{stubs}}

format-check:
    .venv/bin/ruff format --check {{stubs}}

lint:
    .venv/bin/ruff check {{stubs}}

basedpyright:
    .venv/bin/basedpyright {{stubs}}

basedmypy:
    .venv/bin/mypy --no-incremental --no-strict --strict --disable-error-code=explicit-any --disable-error-code=misc --python-executable {{python}} --python-version 3.13 {{stubs}}

ty:
    .venv/bin/ty check --python .venv --extra-search-path . {{stubs}}

pyrefly:
    .venv/bin/pyrefly check --python-interpreter-path {{python}} --search-path . --summary=none --progress-bar no {{stubs}}
