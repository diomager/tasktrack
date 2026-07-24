## Tutorial from https://pydevtools.com/handbook/tutorial/set-up-a-complete-python-project/
# Set up a complete Python project with uv, Ruff, Pyrefly, pytest, and pre-commit

Five tools turn an empty directory into a project that catches bugs before they reach version control. [uv](https://pydevtools.com/handbook/reference/uv.md) manages the project and its dependencies. [Ruff](https://pydevtools.com/handbook/reference/ruff.md) lints and formats the code. [Pyrefly](https://pydevtools.com/handbook/reference/pyrefly.md) checks types. [pytest](https://pydevtools.com/handbook/reference/pytest.md) runs tests. [pre-commit](https://pydevtools.com/handbook/how-to/how-to-set-up-pre-commit-hooks-for-a-python-project.md) wires Ruff, Pyrefly, and pytest into a Git hook that fires on every commit.

This tutorial builds a small task tracker and layers each tool in one at a time: scaffold the project, write code, add linting, add type checking, add tests, then lock it all down with pre-commit. By the end, a single `git commit` runs three quality gates automatically.

Everything here runs on your machine. To carry the same uv, Ruff, Pyrefly, and pytest stack into GitHub Actions and publish to PyPI, see [Build and Publish a Python Package](https://pydevtools.com/handbook/tutorial/build-and-publish-a-python-package.md).
