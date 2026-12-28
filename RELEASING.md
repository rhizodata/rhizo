# Releasing Rhizo

Rhizo ships as two PyPI packages that are released together:

- **`rhizo-core`**: the Rust extension (`rhizo_python/`), versioned in `Cargo.toml`
- **`rhizo`**: the Python layer (`python/`), versioned from the git tag by `setuptools_scm`

## Steps

1. **Bump the version** in `rhizo_core/Cargo.toml` and `rhizo_python/Cargo.toml`, then run
   `cargo check --all` so `Cargo.lock` picks it up.
2. **Add a `CHANGELOG.md` entry** for the new version.
3. **Open a pull request.** Two workflows must pass:
   - **CI**: Rust lint and tests, plus the Python tests on Linux, Windows and macOS
     (including the oldest supported Python with the oldest supported dependencies).
   - **Publish to PyPI (dry run)**: builds the real wheels and the sdist and runs the test
     suite against each built wheel. Nothing is uploaded on a pull request. The dry run
     only triggers when packaging files change (`rhizo_python/**`, `publish.yml`,
     `python/pyproject.toml`); the version bump in step 1 is enough to trigger it.
4. **Merge** the pull request into `main`.
5. **Create a GitHub release** with the tag `vX.Y.Z` targeting `main`. Publishing the release
   runs the same build and test jobs, then uploads `rhizo-core` followed by `rhizo`.
6. **Verify** in a clean environment:

   ```bash
   python -m venv /tmp/rhizo-check && /tmp/rhizo-check/bin/pip install rhizo
   /tmp/rhizo-check/bin/python -c "import rhizo; print(rhizo.__version__)"
   ```

## Good to know

- **PyPI versions are permanent.** A version number cannot be uploaded twice. If a release
  goes wrong after anything was uploaded, fix it and release the next patch version.
- **One wheel per platform.** The extension is built against Python's stable ABI
  (`abi3-py39`), so a single wheel serves every CPython 3.9 or newer. Wheels are built for
  Linux (x86_64, aarch64), Windows (x86_64) and macOS (arm64, x86_64); other platforms
  build from the sdist and need a Rust toolchain.
- **Scheduled CI can switch itself off.** GitHub disables scheduled workflows after 60 days
  without repository activity. Only `scheduled.yml` is affected; re-enable it from the
  Actions tab. Pull-request checks in `ci.yml` keep working regardless.
