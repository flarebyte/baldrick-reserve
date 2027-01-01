# Shared file catalog

These files are the source of truth for unchanged copies in the listed consumer
repositories. Use `shared/<language>/<profile>/<consumer-relative-path>` for new
curated entries. Legacy templates remain separate and are not implicitly managed.

## Thoth metadata pipelines

Run these configs from the consumer repository root using
`thoth run --config <filename>`. They require Thoth with input-pipeline/Lua/shell
support, a POSIX shell, Node.js 24+, and npm/npx. The Go pipelines pass source
paths as positional arguments and pin `maat-ostraca@0.9.0`. The TypeScript pipeline uses an
unpinned Maat package. The first run may require npm registry access. Output goes
to `thoth-meta/` (durable YAML) and `temp/` (debug JSON). Consumers should ignore
the debug directory. No executable bit is required for these CUE files.

| Canonical path | Purpose | Verified consumers |
| --- | --- | --- |
| `go/all/pipeline-go-maat.thoth.cue` | Go production imports and function names | `flarebyte/gh-arrow`, `flarebyte/gh-flarebyte`, `flarebyte/baldrick-flying-buttress` |
| `go/all/pipeline-go-test-maat.thoth.cue` | Go test imports and function names | `flarebyte/gh-arrow`, `flarebyte/gh-flarebyte`, `flarebyte/baldrick-flying-buttress` |
| `typescript/cli/pipeline-ts-e2e-maat.thoth.cue` | Imports and test titles from `e2e/**/*.test.ts` and `e2e/**/*.suite.ts` | `flarebyte/gh-flarebyte`; `flarebyte/gh-arrow` retains an identical inactive copy |

Verification: every listed consumer copy was compared byte-for-byte with the
promoted file in sibling checkouts. Go source/test layouts were inspected in
`gh-arrow` and `gh-flarebyte`; the latter has matching TypeScript e2e files.
The two Go pipelines previously generated 27 successful analysis records for
`gh-arrow`. No TypeScript execution or new analysis generation was performed
as part of promotion. Go discovery also includes fixture Go files when present;
consumers must assess that scope before adopting the unchanged config.

The TypeScript pipeline has no matching files in `gh-arrow`; copying or syncing
it does not enable an e2e test workflow there. These pipelines analyze source
structure and do not execute tests. Go method maps and test-case titles are
outside the selected Go rule set. All pipelines keep going on errors; inspect
debug records rather than relying only on populated YAML files.

## Python Thoth metadata pipelines

| Canonical path | Purpose | Verified consumers |
| --- | --- | --- |
| `python/all/pipeline-python-maat.thoth.cue` | Python source imports, functions, methods, and classes | `flarebyte/astrea-fake-mail-generator` |
| `python/all/pipeline-python-test-maat.thoth.cue` | Python test symbols and statically detected test titles | `flarebyte/astrea-fake-mail-generator` |

Run from the consumer root with `thoth run --config <filename>`. Requirements:
Thoth with input-pipeline/Lua/shell support, `sh`, Node.js 24+, and npm/npx.
These pipelines pin `maat-ostraca@0.9.0`; the initial run needs npm registry
access. They analyze source statically without importing or executing Python.
No executable bit is required.

Discovery respects `.gitignore`, excludes common virtual environments and build
outputs, and does not assume a package name or `src/` layout. Files in `test/`
or `tests/`, or named `test_*.py` or `*_test.py`, use the test pipeline. Other
Python files, including maintenance scripts, use the source pipeline. Repositories
with other test conventions must assess compatibility before adopting these
files unchanged.

Durable YAML goes to `thoth-meta/python/` and `thoth-meta/python-test/`; ignore
debug JSON under `temp/`. Generated symbol lists refresh while curated `purpose`,
`responsibilities`, and `architecture_notes` survive merges. Pipelines fail fast
on analysis errors. Test titles are not a runtime test count. Deleted or moved
source files need explicit metadata cleanup.

Verification: both promoted files match the consumer byte-for-byte. Both
pipelines ran successfully in `astrea-fake-mail-generator`, covering all 22
tracked Python files exactly once, including release scripts, pytest functions,
and unittest methods. A second run preserved structural and curated metadata.
Other Python consumers have not yet been verified. Consumer remote integration
is pending a published immutable reserve commit containing these files.

## Go CLI profiles

| Consumer | Profiles |
| --- | --- |
| Standalone Go CLI | `go/all` and `go/cli` |
| Go GitHub CLI extension | `go/all`, reusable files from `go/cli`, and extension-specific files from `go/gh-extension` |

Map each destination once. Both profiles can also use the language-independent
Python test metadata pipeline under `python/all`. New Arrow manifests should
use `go/cli` for the shared readiness script and the portable contributor
guide, Corkboard, ignore-rule, and Thoth checks. The equivalent legacy
`go/gh-extension` paths remain available for existing manifests.

### Standalone Go CLI repository checks

Map `go/cli/e2e/repo_organisation/` one file at a time, including
`__init__.py`. The suite checks repository docs, Go binary and Python E2E
configuration, local artifacts, and metadata. The GitHub safeguards require
default-branch protection, squash merge, automatic branch deletion, enforced
coverage, and a pull-request workflow named `ci.yml` with a job named
`CI passed`. Verify that check on a real pull request before applying the
declared rulesets. It requires Git and Python
3.9 or later. Run from the consumer root:

```sh
python3 -B -m unittest discover -s e2e/repo_organisation -t e2e -v
```

Extensions can reuse the portable checks alongside their own configuration,
README, and workflow checks. When mixing profiles, use the extension
`__init__.py` if any selected check imports its `extension_name` helper.
Standalone CLIs use the `cli` initializer and standalone README,
configuration, and workflow checks. The CLI workflow check covers PR CI.
Extensions can keep their own checks for manual release workflow triggers.

Verified in isolated checkouts against the full profile in Flyb and against
a mix of portable and extension-specific checks in `gh-corkboard`. The
optional Corkboard layout check skips when a checkout has no local board.

### Shared Go CLI PR readiness

Map `go/cli/ready.sh` to `ready.sh` and run `bash ./ready.sh` on a feature
branch. It uses Git, GitHub CLI with `gh-flarebyte`, the consumer’s configured
format and E2E tools, `jscpd`, `scc`, and the configured metadata tools.
Requirements and checks are otherwise the same as for the legacy extension
script below. Arrow sync copies file contents. Use Bash explicitly after
syncing, or restore executable mode with `chmod +x ready.sh`.

## Go GitHub CLI extension repository checks

`go/gh-extension/e2e/repo_organisation/` contains the shared Python unittest
suite for Go GitHub CLI extension repositories. Map each Python file to the
same path under the consumer's `e2e/repo_organisation/`, including
`__init__.py`. The files require Git and Python 3.9 or later and run from the
consumer checkout. They cover repository documentation, Flarebyte settings,
workflow triggers, ignore rules, Thoth metadata, and local Corkboard layout.
No executable bit is required.

Set the release version directly with `release.version` in
`.gh-flarebyte.cue` for new extensions. An existing project can use
`release.versionSource` with `main.project.yaml` when that file also stores
other project metadata. Move a standalone version into the Flarebyte
configuration and remove the version-only YAML file.

Run `python3 -B -m unittest discover -s e2e -t e2e -p 'test_*.py'` from the
consumer root. The suite was verified in `flarebyte/gh-ludex`, and all
nine promoted files match that consumer byte-for-byte. Other repositories
may need to align their repository configuration before adopting the suite.

## Go GitHub CLI extension PR readiness

Map `go/gh-extension/ready.sh` to `ready.sh` in the consumer checkout.
Run `bash ./ready.sh` with Git and the Flarebyte, Arrow, and Dependency Pulse
GitHub CLI extensions installed. The checkout needs a local `main` or `origin/main`
for comparison, a release version configured in Flarebyte, and a
`sync.gh-arrow.cue` manifest. The script runs Flarebyte formatting, lint, builds,
coverage, duplicate-code detection, complexity, metadata, end-to-end tests,
and the version comparison. It also runs `gh flarebyte repo audit` to audit
GitHub repository settings and `gh arrow sync check` to check shared files
for drift. It runs `gh dependency-pulse list go --check` to assess direct Go
dependencies before checking the current branch. The repository audit and
dependency check require network access.
Checkouts with `.gh-directory-canopy.cue` also need the Directory Canopy
extension and run `gh directory-canopy run --all`.

Initial consumer: `flarebyte/gh-ludex`.

The extension script also runs `gh flarebyte doc` when `doc/` contains a Flyb
or Seer manifest. It lints `doc/design-meta/app.flyb.cue` before generation
when that manifest exists. Install Flyb or Seer for the manifests in use.

## Shared Flyb design table schemas

`common/all/doc/design-meta/schemas/` provides reusable JSON Schema Draft
2020-12 contracts for Flyb CSV notes. The build artifacts, command exit codes,
command feedback, and command success schemas are verified in
`flarebyte/gh-flarebyte`. Map only the schemas whose CSV columns and meanings
match the consumer's tables. Verify with
`flyb lint documents --config doc/design-meta/app.flyb.cue`. No executable
modes are required.

## Updating consumers

Change the canonical file here and validate it against compatible consumers.
Publish the Reserve revision before updating consumers that read the default
branch remotely. Consumer manifests should map each source and destination
explicitly. Use `gh arrow sync check` to audit drift, `gh arrow sync diff`
to review it, and `gh arrow sync` to apply it separately from builds and
tests. Sync replaces the listed local files. Existing consumers on older
pin-based workflows can migrate separately.
