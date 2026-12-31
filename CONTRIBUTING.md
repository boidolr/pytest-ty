# Contributing to pytest-ty

Run the tox matrix before opening a pull request. A test passing in your local
pytest installation only covers one Python and pytest combination.

## Set up the test tools

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
this command from the repository root:

```sh
uv tool install --with tox-uv-bare 'tox>=4'
```

The required interpreters are defined in [`tox.ini`](tox.ini). List the
configured environments with `tox list`. To see which Python version each
environment needs, run:

```sh
tox list
tox config -k base_python
```

`tox config -k base_python` prints a label such as `py311` for each environment.

Install missing interpreters with `uv python install`. Without arguments it
installs only the latest Python, so pass the versions the matrix needs. Keep
this list in sync with [`tox.ini`](tox.ini):

```sh
uv python install 3.11 3.12 3.13 3.14 3.14t 3.15 pypy3.12
```

You can also use interpreters you already have if tox can find them. Install
only the interpreters you need when running a subset of the matrix.

## Run the compatibility matrix

```sh
tox -p --skip-missing-interpreters false
```

`-p` runs the environments in parallel. `--skip-missing-interpreters false` is
tox's default. It is spelled out to make it explicit that a missing interpreter
fails the run instead of leaving a gap in coverage.

[`tox.ini`](tox.ini) defines the full matrix and tool environments. Use
`tox list` to see the current environment names.

## Run a smaller check while developing

Choose one or more environment names from `tox list`, then run:

```sh
tox -e ENV1,ENV2
tox -e ENV1 -- tests/test_pytest_ty.py -k failure
```

The first command tests the selected environments. The second runs only tests
matching `failure` in one environment; arguments after `--` go to pytest. Run
the full matrix again before submitting your changes.

## Run lint and type checks only

For changes that only affect linting, formatting, or type annotations, run the
tool environments in one command:

```sh
tox -e check,format,type-min,type-max
```
