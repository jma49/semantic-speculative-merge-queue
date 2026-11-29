# Homebrew/brew: annotation packet

Evidence only; no pre-labels.

### 316. `Homebrew/brew#23765@2026-09-04T08:02:46Z`
- PR: https://github.com/Homebrew/brew/pull/23765 · removed 2026-09-04T08:02:46Z by github-merge-queue · admitted 2026-09-04T07:53:12Z · group head `afbd8f9b34d7` · base `ae891441489c`
- PR files (2): `Library/Homebrew/extend/os/mac/unpack_strategy/zip.rb`, `Library/Homebrew/test/unpack_strategy/zip_spec.rb`
- head at attempt `e30b53af6bf1` (merge-group commit parent); t_ci 2026-09-03T23:52:01Z; head at next event `e30b53af6bf1`; next event {'at': '2026-09-04T11:18:29Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-04T11:18:29Z head `e30b53af6b` → merged
- final: MERGED head `e30b53af6bf1` merged 2026-09-04T11:30:14Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `home/linuxbrew/.cache/Homebrew/api/formula.jws.json`
- base delta to merge commit: 21 files
#### Failing jobs
- **CI / formula audit** [failure, attempt 1] failed steps ['Run brew audit --skip-style on homebrew/core'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/33850810872/job/100953291680
  - annotation failure `.github`:19 Process completed with exit code 1.
  - annotation failure `.github`:15 Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/6.0.21-79-gafbd8f9\ \(Linux\;\ x86_64\ Ubuntu\ 24.04.4\ LTS\)\ curl/8.5.0 --header Accept-Language:\ en --fail --progress-bar --
```text
##[endgroup]
+ brew audit --skip-style --except=version --tap=homebrew/core
##[error]Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/6.0.21-79-gafbd8f9\ \(Linux\;\ x86_64\ Ubuntu\ 24.04.4\ LTS\)\ curl/8.5.0 --header Accept-Language:\ en --fail --progress-bar --silent --remote-time --output /home/linuxbrew/.cache/Homebrew/api/formula.jws.json --locati
curl: (35) Recv failure: Connection reset by peer
HTTP status: 000

##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  3f1e7d6d043cea985e922741563a520c87f69314e1a06f86e68227c50623b036 sh -c "cat /etc/*release | grep ^ID"
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, copilot-pull-request-reviewer=success, deploy=skipped, docker (arm64 Ubuntu 22.04)=success, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 22.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-04T11:18:29Z head `e30b53af6b`; merged 2026-09-04T11:30:14Z; removed 2026-09-04T11:30:14Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 11, 21 files
artefact matches in base files: none
#### Candidate partners (5: landed in (t_ci, group creation] + in flight ahead)
- #23764 [in_flight]   — 5 files, no match
- #23763 [in_flight]   — 2 files, no match
- #23762 [landed] 2026-09-04T07:41:06Z Merge pull request #23762 from Homebrew/cask-artifact-recovery-jws — 2 files, no match
- #23763 [landed] 2026-09-04T07:50:56Z Merge pull request #23763 from Homebrew/formula_creator-ruby — 2 files, no match
- #23764 [landed] 2026-09-04T07:51:20Z Merge pull request #23764 from Homebrew/formula-cargo-offline — 5 files, no match

### 317. `Homebrew/brew#23918@2026-09-10T05:27:21Z`
- PR: https://github.com/Homebrew/brew/pull/23918 · removed 2026-09-10T05:27:21Z by github-merge-queue · admitted 2026-09-10T05:21:39Z · group head `1c9a5019c0aa` · base `c1016b595ee8`
- PR files (10): `Library/Homebrew/bottle_transition.rb`, `Library/Homebrew/dev-cmd/pr-upload.rb`, `Library/Homebrew/github_runner_matrix.rb`, `Library/Homebrew/test/bottle_transition_spec.rb`, `Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`, `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/github_runner_matrix_spec.rb`, `Library/Homebrew/test/test_bot/bottles_fetch_spec.rb`, `Library/Homebrew/test_bot/bottles_fetch.rb`, `Library/Homebrew/test_runner_formula.rb`
- head at attempt `4fcf9e2e0467` (merge-group commit parent); t_ci 2026-09-10T04:48:15Z; head at next event `58ab6415d0fa`; next event {'at': '2026-09-10T05:48:41Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-10T05:48:41Z head `58ab6415d0` → merged
- final: MERGED head `58ab6415d0fa` merged 2026-09-10T06:01:18Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/3cdb78d0f62ad29dd32de765782654f4eedea607/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`, `opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`, `opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `opt/homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`, `test/bottle_transition_spec.rb`, `test/cmd/install_spec.rb`, `test/cmd/shellenv_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/dev-cmd/audit_spec.rb`, `test/dev-cmd/determine-test-runners_spec.rb`, `test/formula_versions_spec.rb`, `test/support/helper/spec/shared_context/integration_test.rb`, `test/tab_spec.rb`, `utils/popen.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (generic OS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34440772144/job/102755164406
  - annotation failure `.github`:172 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`:50 Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed


```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-2e1d51cc085514b838a411958adc91596161855da84f2f447dd7eb6b615b288d
Received 0 of 40678598 (0.0%), 0.0 MBs/sec
Received 40678598 of 40678598 (100.0%), 23.1 MBs/sec
Cache Size: ~39 MB (40678598 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/1f16318f-3f25-419d-9493-b099f664eb9b/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 42258
....................F
##[error]Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed


................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2997-caj56g/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x00007f892cc6f6a8 /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2997-caj56g/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x00007f892c4d2760 /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'

     1.3) Failure/Error: expect(File.read(github_output)).not_to be_empty

          Errno::ENOENT:
...
  Tab::create records a non-default bottle build prefix
    8.82 seconds ./test/tab_spec.rb:476
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    7.12 seconds ./test/cmd/upgrade_spec.rb:138

...
Line Coverage: 62.48% (45855 / 73391)
Branch Coverage: 34.87% (10404 / 29838)
Tests Failed



Took 362 seconds (6:02)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/3cdb78d0f62ad29dd32de765782654f4eedea607/setup-homebrew/post.sh false
```
- **CI / tests (generic OS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34440772144/job/102755164462
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:84 BottleTransition when the base has a universal bottle does not enrol universal bottles in transition CI

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebre
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:122 BottleTransition when a pull request targets a topic branch checks coverage against that branch

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebre
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:146 BottleTransition when the formula is new does not require transition coverage

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse 
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:136 BottleTransition when the package version is unchanged still requires evidence of transition coverage

Failure/Error:
  expect do
    transition.check!(current, tags: [Utils::Bottles.tag(:arm64_tahoe)])
  end.to raise_error(UsageError, /before publishing or merging/)

  expected UsageError with mess
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:165 BottleTransition when running against a pull request base branch uses the base branch instead of the default branch

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/T
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:198 BottleTransition fails closed when the base formula cannot be loaded

Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

  expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:64 BottleTransition does not enrol a formula with only older macOS bottles

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --veri
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:60 BottleTransition uses base-branch coverage even when the new version has no bottle block

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core 
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-2e1d51cc085514b838a411958adc91596161855da84f2f447dd7eb6b615b288d
Received 0 of 40678598 (0.0%), 0.0 MBs/sec
Received 40678598 of 40678598 (100.0%), 29.3 MBs/sec
Cache Size: ~39 MB (40678598 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/f25e4700-f8bd-4dd9-940d-89340ae8347a/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Skipped: zsh is not installed
.....................................................................................................F
##[error]BottleTransition accepts an all bottle as replacement coverage

Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

  expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:80:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition rejects publication that drops transition coverage

Failure/Error:
...
  end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

  expected UsageError with message matching /Build an arm64_golden_gate bottle for 2.0/, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:76:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition uses base-branch coverage even when the new version has no bottle block

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition does not enrol a formula with only older macOS bottles

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition fails closed when the base formula cannot be loaded

Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

  expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:204:in 'block (2 levels) in <top (required)>'
....F
##[error]BottleTransition when running against a pull request base branch uses the base branch instead of the default branch

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition when the package version is unchanged still requires evidence of transition coverage

Failure/Error:
...
  end.to raise_error(UsageError, /before publishing or merging/)

  expected UsageError with message matching /before publishing or merging/, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:141:in 'block (3 levels) in <top (required)>'
.F
##[error]BottleTransition when the formula is new does not require transition coverage

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
... [excerpt truncated] ...

  1) BottleTransition accepts an all bottle as replacement coverage
     Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

       expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
       end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

       expected UsageError with message matching /Build an arm64_golden_gate bottle for 2.0/, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  3) BottleTransition uses base-branch coverage even when the new version has no bottle block
     Failure/Error: expect(transition.required?(current)).to be true

     ErrorDuringExecution:
...

  4) BottleTransition does not enrol a formula with only older macOS bottles
     Failure/Error: expect(transition.required?(current)).to be false

     ErrorDuringExecution:
...

  5) BottleTransition fails closed when the base formula cannot be loaded
     Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

       expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-2854-stlrvh/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  6) BottleTransition when running against a pull request base branch uses the base branch instead of the default branch
     Failure/Error: expect(transition.required?(current)).to be true

     ErrorDuringExecution:
```
- **CI / tests (macOS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34440772144/job/102755164534
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:122 BottleTransition when a pull request targets a topic branch checks coverage against that branch

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/ho
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:136 BottleTransition when the package version is unchanged still requires evidence of transition coverage

Failure/Error:
  expect do
    transition.check!(current, tags: [Utils::Bottles.tag(:arm64_tahoe)])
  end.to raise_error(UsageError, /before publishing or merging/)

  expected UsageError with mess
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:84 BottleTransition when the base has a universal bottle does not enrol universal bottles in transition CI

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/ho
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:146 BottleTransition when the formula is new does not require transition coverage

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-p
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:60 BottleTransition uses base-branch coverage even when the new version has no bottle block

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:73 BottleTransition rejects publication that drops transition coverage

Failure/Error:
  expect do
    transition.check!(current, tags: [Utils::Bottles.tag(:arm64_tahoe)])
  end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

  expected UsageError with message matching /Build a
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:198 BottleTransition fails closed when the base formula cannot be loaded

Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

  expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-1
  - annotation failure `/opt/homebrew/Library/Homebrew/test/bottle_transition_spec.rb`:79 BottleTransition accepts an all bottle as replacement coverage

Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

  expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-2e1d51cc085514b838a411958adc91596161855da84f2f447dd7eb6b615b288d
Received 45471359 of 45471359 (100.0%), 45.2 MBs/sec
Cache Size: ~43 MB (45471359 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/9eabc632-7d4b-4473-a5dd-b69e7735a19b/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 32407
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed


................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12571-i7elc0/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x000000013d87f5a8 /opt/homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12571-i7elc0/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x000000012c13eca0 /opt/homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'

     1.3) Failure/Error: expect(File.read(github_output)).not_to be_empty

          Errno::ENOENT:
...
  Homebrew::DevCmd::Audit audits a Formula and Cask
    4.54 seconds ./test/dev-cmd/audit_spec.rb:10
  FormulaVersions#formula_at_revision error handling skips unexpected script errors while loading
    3.35 seconds ./test/formula_versions_spec.rb:135

...
Skipped: fish is not installed
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]BottleTransition does not enrol a formula with only older macOS bottles

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition accepts an all bottle as replacement coverage

Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

  expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:80:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition fails closed when the base formula cannot be loaded

Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

  expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:204:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition rejects publication that drops transition coverage

Failure/Error:
...
... [excerpt truncated] ...

  1) BottleTransition does not enrol a formula with only older macOS bottles
     Failure/Error: expect(transition.required?(current)).to be false

     ErrorDuringExecution:
...

  2) BottleTransition accepts an all bottle as replacement coverage
     Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

       expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  3) BottleTransition fails closed when the base formula cannot be loaded
     Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

       expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
       end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

       expected UsageError with message matching /Build an arm64_golden_gate bottle for 2.0/, got #<ErrorDuringExecution:"Failure while executing; `git -C /private/tmp/homebrew-tests-20260910-12572-tm6vjv/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  5) BottleTransition uses base-branch coverage even when the new version has no bottle block
     Failure/Error: expect(transition.required?(current)).to be true

     ErrorDuringExecution:
...

  6) BottleTransition when the formula is new does not require transition coverage
     Failure/Error: expect(transition.required?(current)).to be false

     ErrorDuringExecution:
```
- **CI / tests (Linux, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34440772144/job/102755164563
  - annotation failure `.github`:172 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`:50 Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed


```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-2e1d51cc085514b838a411958adc91596161855da84f2f447dd7eb6b615b288d
Received 33554432 of 40692742 (82.5%), 32.0 MBs/sec
Received 40692742 of 40692742 (100.0%), 36.0 MBs/sec
Cache Size: ~39 MB (40692742 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/3470a7ba-e453-44ed-b1ee-d0f4263ec125/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 7151
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed


...........................................................................................................................................................................................................

Failures:

  1) Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3139-3jpypx/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x00007f6ca22cba30 /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3139-3jpypx/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x00007f6ca00bae50 /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'

     1.3) Failure/Error: expect(File.read(github_output)).not_to be_empty

          Errno::ENOENT:
...
Line Coverage: 64.99% (47697 / 73391)
Branch Coverage: 36.55% (10905 / 29834)
Tests Failed



Took 301 seconds (5:01)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/3cdb78d0f62ad29dd32de765782654f4eedea607/setup-homebrew/post.sh false
```
- **CI / tests (Linux, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34440772144/job/102755164584
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:137 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:95 brew shellenv preserves existing FPATH entries and adds completions for zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:79 brew shellenv exports Homebrew's directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:100 brew shellenv prepends default man directories in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:95 brew shellenv preserves existing FPATH entries and adds completions for csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:100 brew shellenv prepends default man directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:87 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:100 brew shellenv prepends default man directories in fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-2e1d51cc085514b838a411958adc91596161855da84f2f447dd7eb6b615b288d
Received 40692742 of 40692742 (100.0%), 149.8 MBs/sec
Cache Size: ~39 MB (40692742 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/75dba0c2-88ca-449b-a7f0-4ccfadf03efe/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 59924
..................................................................................................................................................................................................................................................................F
##[error]BottleTransition rejects publication that drops transition coverage

Failure/Error:
...
  end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

  expected UsageError with message matching /Build an arm64_golden_gate bottle for 2.0/, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:76:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition accepts an all bottle as replacement coverage

Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

  expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:80:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition uses base-branch coverage even when the new version has no bottle block

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition does not enrol a formula with only older macOS bottles

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition fails closed when the base formula cannot be loaded

Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

  expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:204:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition when running against a pull request base branch uses the base branch instead of the default branch

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition when the base has a universal bottle does not enrol universal bottles in transition CI

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition when the formula is new does not require transition coverage

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
.....F
##[error]BottleTransition when a pull request targets a topic branch checks coverage against that branch

Failure/Error: expect(transition.required?(current)).to be true

ErrorDuringExecution:
... [excerpt truncated] ...
     # ./test/cmd/shellenv_spec.rb:95

Failures:

  1) BottleTransition rejects publication that drops transition coverage
...
       end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

       expected UsageError with message matching /Build an arm64_golden_gate bottle for 2.0/, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  2) BottleTransition accepts an all bottle as replacement coverage
     Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

       expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  3) BottleTransition uses base-branch coverage even when the new version has no bottle block
     Failure/Error: expect(transition.required?(current)).to be true

     ErrorDuringExecution:
...

  4) BottleTransition does not enrol a formula with only older macOS bottles
     Failure/Error: expect(transition.required?(current)).to be false

     ErrorDuringExecution:
...

  5) BottleTransition fails closed when the base formula cannot be loaded
     Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

       expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3014-ymtlzo/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
```
- **CI / tests (no Sorbet)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34440772144/job/102755164664
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:95 brew shellenv preserves existing FPATH entries and adds completions for csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:79 brew shellenv exports Homebrew's directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:137 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:95 brew shellenv preserves existing FPATH entries and adds completions for fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:123 brew shellenv preserves Info directories in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:87 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:87 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:137 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-2e1d51cc085514b838a411958adc91596161855da84f2f447dd7eb6b615b288d
Received 0 of 40692742 (0.0%), 0.0 MBs/sec
Received 40692742 of 40692742 (100.0%), 24.8 MBs/sec
Cache Size: ~39 MB (40692742 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/de03595c-1b5f-4356-93ae-a3a8c919fc22/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-no-sorbet-linux-parallel-runtime-34414554002-1
Received 10952 of 10952 (100.0%), 0.0 MBs/sec
Cache Size: ~0 MB (10952 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/1fecdf02-6f46-4e0c-8b09-974abc933b41/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
  Homebrew::Cmd::InstallCmd when installing HEAD installs a HEAD Formula
    6.45 seconds ./test/cmd/install_spec.rb:611
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    6.42 seconds ./test/cmd/upgrade_spec.rb:138
  Homebrew::DevCmd::Bottle builds a bottle for the given Formula
...
Randomized with seed 10811
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed


.........................................................................................................................

Failures:

  1) Homebrew::DevCmd::DetermineTestRunners preserves base-branch transition coverage after the bottle block is removed
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3095-w23qa1/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x00007fc37e71f680 /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'
...
              .and be_a_success

               expected block to not output to stderr, but output "Error: Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3095-w23qa1/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"

            ...and:

               expected #<Proc:0x00007fc38c192268 /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb:67> to be a success
          # ./test/dev-cmd/determine-test-runners_spec.rb:68:in 'block (2 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:299:in 'block (2 levels) in <top (required)>'

     1.3) Failure/Error: expect(File.read(github_output)).not_to be_empty

          Errno::ENOENT:
...
Randomized with seed 10811
................................................................................................................................................F
##[error]BottleTransition accepts an all bottle as replacement coverage

Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

  expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3097-wepz4a/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
    # ./test/bottle_transition_spec.rb:80:in 'block (2 levels) in <top (required)>'
F
##[error]BottleTransition does not enrol a formula with only older macOS bottles

Failure/Error: expect(transition.required?(current)).to be false

ErrorDuringExecution:
  Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3097-wepz4a/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\^\{commit\}` exited with 128. Here's the output:
F
##[error]BottleTransition fails closed when the base formula cannot be loaded

Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

  expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3097-wepz4a/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
    # ./utils/popen.rb:21:in 'Utils.popen_read'
    # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
... [excerpt truncated] ...

  1) brew shellenv exports Homebrew's directories in csh
...
     # ./test/cmd/shellenv_spec.rb:137

Failures:

  1) BottleTransition accepts an all bottle as replacement coverage
     Failure/Error: expect { transition.check!(current, tags: [Utils::Bottles.tag(:all)]) }.not_to raise_error

       expected no Exception, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3097-wepz4a/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  2) BottleTransition does not enrol a formula with only older macOS bottles
     Failure/Error: expect(transition.required?(current)).to be false

     ErrorDuringExecution:
...

  3) BottleTransition fails closed when the base formula cannot be loaded
     Failure/Error: expect { transition.required?(current) }.to raise_error(FormulaUnreadableError)

       expected FormulaUnreadableError, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3097-wepz4a/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...
       end.to raise_error(UsageError, /Build an arm64_golden_gate bottle for 2.0/)

       expected UsageError with message matching /Build an arm64_golden_gate bottle for 2.0/, got #<ErrorDuringExecution:"Failure while executing; `git -C /var/tmp/homebrew-tests-20260910-3097-wepz4a/prefix/Library/Taps/homebrew/homebrew-core rev-parse --verify c1016b595ee8ffc5624a8e63071fe235abbbba5c\\^\\{commit\\}` exited with 128. Here's the output:\n"> with backtrace:
         # ./utils/popen.rb:21:in 'Utils.popen_read'
         # ./utils/popen.rb:46:in 'Utils.safe_popen_read'
...

  5) BottleTransition uses base-branch coverage even when the new version has no bottle block
     Failure/Error: expect(transition.required?(current)).to be true

     ErrorDuringExecution:
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (Linux)=success, analytics (macOS)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, bundle and services (macOS)=success, cask audit=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, syntax=success, tap syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=failure, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (Linux)=success, update-test (macOS)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-09-10T05:38:09Z commit `58ab6415d0` parents=1 Maintain bottle coverage during macOS bootstrap — files: `Library/Homebrew/bottle_transition.rb`, `Library/Homebrew/dev-cmd/pr-upload.rb`, `Library/Homebrew/github_runner_matrix.rb`, `Library/Homebrew/test/bottle_transition_spec.rb`, `Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`, `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/github_runner_matrix_spec.rb`, `Library/Homebrew/test/test_bot/bottles_fetch_spec.rb`, `Library/Homebrew/test_bot/bottles_fetch.rb`, `Library/Homebrew/test_runner_formula.rb`
- 2026-09-10T05:38:16Z force_push `58ab6415d0` parents=1 Maintain bottle coverage during macOS bootstrap — files: `Library/Homebrew/bottle_transition.rb`, `Library/Homebrew/dev-cmd/pr-upload.rb`, `Library/Homebrew/github_runner_matrix.rb`, `Library/Homebrew/test/bottle_transition_spec.rb`, `Library/Homebrew/test/dev-cmd/determine-test-runners_spec.rb`, `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/github_runner_matrix_spec.rb`, `Library/Homebrew/test/test_bot/bottles_fetch_spec.rb`, `Library/Homebrew/test_bot/bottles_fetch.rb`, `Library/Homebrew/test_runner_formula.rb`
#### Later queue events
added 2026-09-10T05:48:41Z head `58ab6415d0`; removed 2026-09-10T06:01:18Z merged; merged 2026-09-10T06:01:19Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 318. `Homebrew/brew#23783@2026-09-13T07:31:14Z`
- PR: https://github.com/Homebrew/brew/pull/23783 · removed 2026-09-13T07:31:14Z by github-merge-queue · admitted 2026-09-13T07:25:26Z · group head `4fa7566c2f0f` · base `2a84c465d9a6`
- PR files (32): `Library/Homebrew/brew.rb`, `Library/Homebrew/brew.sh`, `Library/Homebrew/cask/installer.rb`, `Library/Homebrew/cmd/shellenv.sh`, `Library/Homebrew/dev-cmd/cat.rb`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/env_config.rb`, `Library/Homebrew/formula.rb`, `Library/Homebrew/global.rb`, `Library/Homebrew/mktemp.rb`, `Library/Homebrew/sandbox.rb`, `Library/Homebrew/startup/config.rb`, `Library/Homebrew/style.rb`, `Library/Homebrew/tap.rb`, `Library/Homebrew/test/cask/installer_spec.rb`, `Library/Homebrew/test/cmd/exec_spec.rb`, `Library/Homebrew/test/cmd/shellenv_spec.rb`, `Library/Homebrew/test/dev-cmd/cat_spec.rb`, `Library/Homebrew/test/diagnostic/brew_path_spec.rb`, `Library/Homebrew/test/env_config_spec.rb`, `Library/Homebrew/test/sandbox_shared_spec.rb`, `Library/Homebrew/test/support/helper/spec/shared_context/integration_test.rb`, `Library/Homebrew/test/support/helper/spec/shared_context/integration_test_spec.rb`, `Library/Homebrew/test/support/lib/startup/config.rb`, `Library/Homebrew/test/utils/wrapper_spec.rb` …
- head at attempt `72ddc4f78c49` (merge-group commit parent); t_ci 2026-09-13T07:12:42Z; head at next event `d6fe073d4bd5`; next event {'at': '2026-09-13T08:06:15Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-13T08:06:15Z head `d6fe073d4b` → merged
- final: MERGED head `d6fe073d4bd5` merged 2026-09-13T08:21:15Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/f8d4222eb633e65c2a0157383cf80861fc7fae7f/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/casks_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/formulae_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`, `opt/homebrew/Library/Homebrew/test/cmd/casks_spec.rb`, `opt/homebrew/Library/Homebrew/test/cmd/formulae_spec.rb`, `test/cmd/shellenv_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/utils/pypi_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / syntax** [failure, attempt 1] failed steps ['Run brew typecheck'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34745206241/job/103691747245
  - annotation failure `.github`:27 Process completed with exit code 1.
```text
##[endgroup]
Cache hit for: Linux-rubygems-syntax-d86ca9bb7dd4299d9de8e19b30e99aaa9170681083dfec52c4d2601c9406f3ec
Received 33394351 of 33394351 (100.0%), 113.7 MBs/sec
Cache Size: ~32 MB (33394351 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/34e2e1dd-fae1-4137-bdff-b021d5c85c34/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: syntax-style-cache-c417325864a96b84a62f905ebd4a90f55744222e
Received 578323 of 578323 (100.0%), 5.1 MBs/sec
Cache Size: ~1 MB (578323 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/6f96fb4d-fb6c-4150-a365-d22dc8297501/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Errors: 1
Check https://docs.brew.sh/Typechecking for more information on how to resolve these errors.
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/f8d4222eb633e65c2a0157383cf80861fc7fae7f/setup-homebrew/post.sh false
```
- **CI / tests (Linux, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34745206241/job/103691747355
  - annotation failure `.github`:186 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/formulae_spec.rb`:5 brew formulae prints all installed Formulae

Failure/Error:
  expect { brew_sh "formulae" }
    .to be_a_success
    .and not_to_output.to_stderr

NameError:
  uninitialized constant Test::Helper::IntegrationTest::HOMEBREW_ORIGINAL_BREW_FILE
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/casks_spec.rb`:5 brew casks prints all installed Casks

Failure/Error:
  expect { brew_sh "casks" }
    .to be_a_success
    .and not_to_output.to_stderr

NameError:
  uninitialized constant Test::Helper::IntegrationTest::HOMEBREW_ORIGINAL_BREW_FILE
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-d86ca9bb7dd4299d9de8e19b30e99aaa9170681083dfec52c4d2601c9406f3ec
Received 0 of 40516626 (0.0%), 0.0 MBs/sec
Received 40516626 of 40516626 (100.0%), 29.8 MBs/sec
Cache Size: ~39 MB (40516626 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/410402ee-0e02-4fcd-bd20-1382b1e9f7c9/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 3954
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]brew casks prints all installed Casks

Failure/Error:
...
.................................................................................................................................................................................................................................................................................

Failures:

  1) brew casks prints all installed Casks
...
Randomized with seed 3954
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]brew formulae prints all installed Formulae

Failure/Error:
...
........................................................................................................................................................................................................................................................................................

Failures:

  1) brew formulae prints all installed Formulae
...
Line Coverage: 61.75% (45396 / 73519)
Branch Coverage: 32.97% (9855 / 29895)
Tests Failed



Took 391 seconds (6:31)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/f8d4222eb633e65c2a0157383cf80861fc7fae7f/setup-homebrew/post.sh false
```
- **CI / tests (generic OS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34745206241/job/103691747444
  - annotation failure `.github`:212 Process completed with exit code 1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:231 PyPI.pip_report passes proxy settings into the sandbox

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:251 PyPI.pip_report warns when the available sandbox cannot isolate metadata changes

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:222 PyPI.pip_report captures metadata with a minimal sandbox environment

Skipped: The sandbox is not available.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/formulae_spec.rb`:5 brew formulae prints all installed Formulae

Failure/Error:
  expect { brew_sh "formulae" }
    .to be_a_success
    .and not_to_output.to_stderr

NameError:
  uninitialized constant Test::Helper::IntegrationTest::HOMEBREW_ORIGINAL_BREW_FILE
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/casks_spec.rb`:5 brew casks prints all installed Casks

Failure/Error:
  expect { brew_sh "casks" }
    .to be_a_success
    .and not_to_output.to_stderr

NameError:
  uninitialized constant Test::Helper::IntegrationTest::HOMEBREW_ORIGINAL_BREW_FILE
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-d86ca9bb7dd4299d9de8e19b30e99aaa9170681083dfec52c4d2601c9406f3ec
Received 36318855 of 40513159 (89.6%), 34.6 MBs/sec
Received 40513159 of 40513159 (100.0%), 34.4 MBs/sec
Cache Size: ~39 MB (40513159 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/83dbbf59-5f9e-4cc7-87ef-5802b5161cc1/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 22273
..................................................................................................................................F
##[error]brew casks prints all installed Casks

Failure/Error:
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) brew casks prints all installed Casks
...
Randomized with seed 22273
........................................................................................................................................................................................................................................................................................................................................F
##[error]brew formulae prints all installed Formulae

Failure/Error:
...
.....................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) PyPI.pip_report captures metadata with a minimal sandbox environment
...
     # ./test/utils/pypi_spec.rb:231

Failures:

  1) brew formulae prints all installed Formulae
...
Line Coverage: 59.41% (43674 / 73516)
Branch Coverage: 31.38% (9383 / 29903)
Tests Failed



Took 338 seconds (5:38)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/f8d4222eb633e65c2a0157383cf80861fc7fae7f/setup-homebrew/post.sh false
```
- **CI / tests (no Sorbet)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34745206241/job/103691747471
  - annotation failure `.github`:419 Process completed with exit code 1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-d86ca9bb7dd4299d9de8e19b30e99aaa9170681083dfec52c4d2601c9406f3ec
Received 40516626 of 40516626 (100.0%), 55.9 MBs/sec
Cache Size: ~39 MB (40516626 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/f33aadbf-8c9d-47f2-b496-81f3441bc892/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-no-sorbet-linux-parallel-runtime-34742546656-1
Received 10991 of 10991 (100.0%), 0.1 MBs/sec
Cache Size: ~0 MB (10991 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/060e65a2-db86-440f-91bd-9d397bc2e51a/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 42340
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]brew formulae prints all installed Formulae

Failure/Error:
...
............................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) brew formulae prints all installed Formulae
...
Randomized with seed 42340
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]brew casks prints all installed Casks

Failure/Error:
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv exports Homebrew's directories in csh
...
     # ./test/cmd/shellenv_spec.rb:110

Failures:

  1) brew casks prints all installed Casks
...

Top 3 slowest examples (14.99 seconds, 5.5% of total time):
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    5.63 seconds ./test/cmd/upgrade_spec.rb:138
  SystemCommand when the timeout expires kills the whole process group, including descendants ignoring TERM
...
Randomized with seed 42340
................................................................................................................................................................................................................................................................................................................................................................................................................
Tests Failed

Top 3 slowest examples (9.54 seconds, 3.6% of total time):
...

Took 284 seconds (4:44)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/f8d4222eb633e65c2a0157383cf80861fc7fae7f/setup-homebrew/post.sh false
```
- **CI / tests (macOS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/34745206241/job/103691747510
  - annotation failure `.github`:170 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/cmd/casks_spec.rb`:5 brew casks prints all installed Casks

Failure/Error:
  expect { brew_sh "casks" }
    .to be_a_success
    .and not_to_output.to_stderr

NameError:
  uninitialized constant Test::Helper::IntegrationTest::HOMEBREW_ORIGINAL_BREW_FILE
  - annotation failure `/opt/homebrew/Library/Homebrew/test/cmd/formulae_spec.rb`:5 brew formulae prints all installed Formulae

Failure/Error:
  expect { brew_sh "formulae" }
    .to be_a_success
    .and not_to_output.to_stderr

NameError:
  uninitialized constant Test::Helper::IntegrationTest::HOMEBREW_ORIGINAL_BREW_FILE
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-d86ca9bb7dd4299d9de8e19b30e99aaa9170681083dfec52c4d2601c9406f3ec
Received 45317952 of 45317952 (100.0%), 111.1 MBs/sec
Cache Size: ~43 MB (45317952 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/33af4a29-8696-4c60-91b5-9165a7744df9/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 11227
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]brew formulae prints all installed Formulae

Failure/Error:
...
.................................................................................................................................................................................................................................................................................................................

Failures:

  1) brew formulae prints all installed Formulae
...
Randomized with seed 11227
.....................F
##[error]brew casks prints all installed Casks

Failure/Error:
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) brew casks prints all installed Casks
...
Branch Coverage: 38.81% (11629 / 29967)
Stopped processing SimpleCov as a previous error not related to SimpleCov has been detected
Tests Failed



Took 454 seconds (7:34)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/f8d4222eb633e65c2a0157383cf80861fc7fae7f/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, copilot-pull-request-reviewer=success, deploy=skipped, determine-runners=success, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, macOS 15-arm64=success, macOS 26-arm64=success, macOS 27-arm64=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendor-gems=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-09-13T07:45:06Z commit `477c89731e` parents=1 Deprecate HOMEBREW_BAT_CONFIG_PATH — files: `Library/Homebrew/dev-cmd/cat.rb`, `Library/Homebrew/env_config.rb`, `Library/Homebrew/test/dev-cmd/cat_spec.rb`, `bin/brew`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-09-13T07:45:06Z commit `069e563272` parents=1 Deprecate HOMEBREW_BAT_THEME — files: `Library/Homebrew/dev-cmd/cat.rb`, `Library/Homebrew/env_config.rb`, `Library/Homebrew/test/dev-cmd/cat_spec.rb`, `bin/brew`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-09-13T07:45:06Z commit `7c2a92198e` parents=1 Deprecate HOMEBREW_ALLOWED_TAPS — files: `Library/Homebrew/env_config.rb`, `Library/Homebrew/tap.rb`, `Library/Homebrew/test/env_config_spec.rb`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-09-13T07:45:06Z commit `9329e260c7` parents=1 Deprecate HOMEBREW_FORBIDDEN_CASK_ARTIFACTS — files: `Library/Homebrew/cask/installer.rb`, `Library/Homebrew/env_config.rb`, `Library/Homebrew/test/cask/installer_spec.rb`, `Library/Homebrew/test/env_config_spec.rb`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-09-13T07:45:07Z commit `1aa9a24742` parents=1 Deprecate HOMEBREW_FORBID_CASKS — files: `Library/Homebrew/env_config.rb`, `Library/Homebrew/test/cask/installer_spec.rb`, `Library/Homebrew/test/env_config_spec.rb`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-09-13T07:45:07Z commit `0f32f8a600` parents=1 Deprecate HOMEBREW_ARCH — files: `Library/Homebrew/env_config.rb`, `Library/Homebrew/test/env_config_spec.rb`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-09-13T07:45:07Z commit `d6fe073d4b` parents=1 Deprecate Homebrew wrapper configuration — files: `Library/Homebrew/brew.rb`, `Library/Homebrew/brew.sh`, `Library/Homebrew/cmd/shellenv.sh`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/env_config.rb`, `Library/Homebrew/formula.rb`, `Library/Homebrew/global.rb`, `Library/Homebrew/mktemp.rb`, `Library/Homebrew/sandbox.rb`, `Library/Homebrew/startup/config.rb`, `Library/Homebrew/style.rb`, `Library/Homebrew/test/cmd/exec_spec.rb`, `Library/Homebrew/test/cmd/shellenv_spec.rb`, `Library/Homebrew/test/diagnostic/brew_path_spec.rb`, `Library/Homebrew/test/env_config_spec.rb` …
- 2026-09-13T07:45:12Z force_push `d6fe073d4b` parents=1 Deprecate Homebrew wrapper configuration — files: `Library/Homebrew/brew.rb`, `Library/Homebrew/brew.sh`, `Library/Homebrew/cmd/shellenv.sh`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/env_config.rb`, `Library/Homebrew/formula.rb`, `Library/Homebrew/global.rb`, `Library/Homebrew/mktemp.rb`, `Library/Homebrew/sandbox.rb`, `Library/Homebrew/startup/config.rb`, `Library/Homebrew/style.rb`, `Library/Homebrew/test/cmd/exec_spec.rb`, `Library/Homebrew/test/cmd/shellenv_spec.rb`, `Library/Homebrew/test/diagnostic/brew_path_spec.rb`, `Library/Homebrew/test/env_config_spec.rb` …
#### Later queue events
added 2026-09-13T08:06:15Z head `d6fe073d4b`; merged 2026-09-13T08:21:15Z; removed 2026-09-13T08:21:15Z merged
#### Comments (removal → next admission or +7 d)
- 2026-09-13T08:04:11Z **SMillerDev** (MEMBER): All seems fine to me. The path remediation function confused me a bit, but I think that's just because of the diff.
#### Base since merge base (compare head…group base): ahead_by 2, 3 files
artefact matches in base files: `Library/Homebrew/test/cmd/casks_spec.rb`, `Library/Homebrew/test/cmd/formulae_spec.rb`
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #23867 [in_flight]   — **matches: `Library/Homebrew/test/cmd/casks_spec.rb`, `Library/Homebrew/test/cmd/formulae_spec.rb`, `Library/Homebrew/test/support/helper/spec/shared_context/integration_test.rb`**
- #23867 [landed] 2026-09-13T07:18:30Z Merge pull request #23867 from Homebrew/specs-no-require-tap-trust — **matches: `Library/Homebrew/test/cmd/casks_spec.rb`, `Library/Homebrew/test/cmd/formulae_spec.rb`, `Library/Homebrew/test/support/helper/spec/shared_context/integration_test.rb`**

### 319. `Homebrew/brew#23957@2026-09-13T14:48:38Z`
- PR: https://github.com/Homebrew/brew/pull/23957 · removed 2026-09-13T14:48:38Z by github-merge-queue · admitted 2026-09-13T13:57:21Z · group head `f3d9d2ac7290` · base `d79ef822ab81`
- PR files (2): `Library/Homebrew/os/mac/xcode.rb`, `Library/Homebrew/test/os/mac/xcode_spec.rb`
- head at attempt `320c5fe35dc4` (merge-group commit parent); t_ci 2026-09-13T13:46:07Z; head at next event `320c5fe35dc4`; next event {'at': '2026-09-13T14:55:35Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-13T14:55:35Z head `320c5fe35d` → merged
- final: MERGED head `320c5fe35dc4` merged 2026-09-13T15:07:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **Documentation / docs** [failure, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/Homebrew/brew/actions/runs/34761281360/job/103734447049
  - annotation failure `.github`:1 The hosted runner lost communication with the server. Anything in your workflow that terminates the runner process, starves it for CPU/Memory, or blocks its network access can cause this error.
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, copilot-pull-request-reviewer=success, deploy=skipped, determine-runners=success, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, macOS 15-arm64=success, macOS 26-arm64=success, macOS 27-arm64=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-13T14:55:35Z head `320c5fe35d`; merged 2026-09-13T15:07:35Z; removed 2026-09-13T15:07:35Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 320. `Homebrew/brew#23989@2026-09-16T02:01:15Z`
- PR: https://github.com/Homebrew/brew/pull/23989 · removed 2026-09-16T02:01:15Z by github-merge-queue · admitted 2026-09-16T01:10:03Z · group head `0dfafcf1e2d5` · base `52f15df6850a`
- PR files (1): `README.md`
- head at attempt `d24d7338851f` (merge-group commit parent); t_ci 2026-09-16T00:12:14Z; head at next event `d24d7338851f`; next event {'at': '2026-09-16T02:02:58Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-16T02:02:58Z head `d24d733885` → merged
- final: MERGED head `d24d7338851f` merged 2026-09-16T02:15:20Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **Docker / docker (arm64 Ubuntu 26.04)** [failure, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/Homebrew/brew/actions/runs/35043018714/job/104626832617
  - annotation failure `.github`:1 The hosted runner lost communication with the server. Anything in your workflow that terminates the runner process, starves it for CPU/Memory, or blocks its network access can cause this error.
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=skipped, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-16T02:02:58Z head `d24d733885`; removed 2026-09-16T02:15:19Z merged; merged 2026-09-16T02:15:20Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 321. `Homebrew/brew#24056@2026-09-21T15:30:26Z`
- PR: https://github.com/Homebrew/brew/pull/24056 · removed 2026-09-21T15:30:26Z by github-merge-queue · admitted 2026-09-21T15:20:36Z · group head `a818838e7856` · base `a83186e02a6c`
- PR files (1): `Library/Homebrew/utils/analytics.rb`
- head at attempt `36eb7ad38e1d` (merge-group commit parent); t_ci 2026-09-21T15:03:41Z; head at next event `36eb7ad38e1d`; next event {'at': '2026-09-21T15:32:25Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-21T15:32:25Z head `36eb7ad38e` → merged
- final: MERGED head `36eb7ad38e1d` merged 2026-09-21T16:18:56Z
- facts: runs found True; bad run conclusions ['failure', 'startup_failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / test-bot (Linux containerless)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/35618320090/job/106395313941
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=cancelled, analytics (Linux)=success, analytics (macOS)=cancelled, analytics (macOS)=success, bundle and services (Linux)=cancelled, bundle and services (Linux)=success, bundle and services (macOS)=cancelled, bundle and services (macOS)=success, cask audit=cancelled, cask audit=success, check-commit-format=success, check-commit-format=success, copilot-pull-request-reviewer=failure, deploy=skipped, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, docs=success, formula audit=cancelled, formula audit=success, generate-tags=success, generate-tags=success, manage=success, manage=success, merge=skipped, merge=skipped, syntax=success, syntax=success, tap syntax=cancelled, tap syntax=success, test-bot (Linux Homebrew glibc)=cancelled, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=cancelled, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=cancelled, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=cancelled, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=cancelled, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=cancelled, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=cancelled, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=cancelled, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=cancelled, test-bot (no Sorbet)=success, tests (Linux, 1/2)=cancelled, tests (Linux, 1/2)=success, tests (Linux, 2/2)=cancelled, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=cancelled, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=cancelled, tests (generic OS, 2/2)=success, tests (load-only Linux)=cancelled, tests (load-only Linux)=success, tests (load-only macOS)=cancelled, tests (load-only macOS)=success, tests (macOS, 1/2)=cancelled, tests (macOS, 1/2)=success, tests (macOS, 2/2)=cancelled
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-21T15:32:25Z head `36eb7ad38e`; merged 2026-09-21T16:18:56Z; removed 2026-09-21T16:18:56Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 322. `Homebrew/brew#24053@2026-09-23T21:42:48Z`
- PR: https://github.com/Homebrew/brew/pull/24053 · removed 2026-09-23T21:42:48Z by github-merge-queue · admitted 2026-09-23T21:34:40Z · group head `df8eaf1364d6` · base `dfbd02490c8e`
- PR files (2): `Library/Homebrew/test/utils/curl_spec.rb`, `Library/Homebrew/utils/curl.rb`
- head at attempt `8d3d0323ca72` (merge-group commit parent); t_ci 2026-09-21T15:15:34Z; head at next event `8d3d0323ca72`; next event {'at': '2026-09-23T21:48:36Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-23T21:48:36Z head `8d3d0323ca` → merged
- final: MERGED head `8d3d0323ca72` merged 2026-09-23T22:03:31Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/output_spec.rb`, `opt/homebrew/Library/Homebrew/test/utils/output_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/utils/output_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/35923336413/job/107392381551
  - annotation failure `.github`:161 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/utils/output_spec.rb`:340 Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location

Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

  (Utils::Output).opoo(*(any args))
      expected: 3 times with any arguments
      received: 0 times with any arguments
  - annotation failure `/opt/homebrew/Library/Homebrew/test/utils/output_spec.rb`:331 Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces

Failure/Error:
  expect do
    2.times do |i|
      Class.new { include Utils::Output::Mixin }.new
           .odeprecated("method", caller: ["formula.rb:12", "caller.rb:#{i}"])
    end
  end.to outp
```text
font-tiny5-duo
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
highball: Tool to run Windows games
...
##[endgroup]
Cache hit for: macos-26-tests-rubygems-f035ac6a147c5823444965beda36b66e545fc1f1600605159ca6d4f686acc418
Received 45487052 of 45487052 (100.0%), 156.0 MBs/sec
Cache Size: ~43 MB (45487052 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/dec54e52-d4bd-48ff-8c12-7ff0b48b9b91/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 18487
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces

Failure/Error:
...
  end.to output("Warning: Calling method is deprecated! There is no replacement.\n").to_stderr

  expected block to output "Warning: Calling method is deprecated! There is no replacement.\n" to stderr, but output nothing
  Diff:
  @@ -1 +0,0 @@
  -Warning: Calling method is deprecated! There is no replacement.
F
##[error]Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location

Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

  (Utils::Output).opoo(*(any args))
      expected: 3 times with any arguments
      received: 0 times with any arguments
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces
...
       end.to output("Warning: Calling method is deprecated! There is no replacement.\n").to_stderr

       expected block to output "Warning: Calling method is deprecated! There is no replacement.\n" to stderr, but output nothing
       Diff:
       @@ -1 +0,0 @@
...

  2) Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location
     Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

       (Utils::Output).opoo(*(any args))
           expected: 3 times with any arguments
           received: 0 times with any arguments
     # ./test/utils/output_spec.rb:341:in 'block (4 levels) in <top (required)>'

...
Line Coverage: 69.66% (52259 / 75023)
Branch Coverage: 42.25% (12912 / 30560)
Tests Failed



Took 849 seconds (14:09)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh false
```
- **CI / tests (no Sorbet)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/35923336413/job/107392381786
  - annotation failure `.github`:410 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/output_spec.rb`:340 Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location

Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

  (Utils::Output).opoo(*(any args))
      expected: 3 times with any arguments
      received: 0 times with any arguments
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/output_spec.rb`:331 Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces

Failure/Error:
  expect do
    2.times do |i|
      Class.new { include Utils::Output::Mixin }.new
           .odeprecated("method", caller: ["formula.rb:12", "caller.rb:#{i}"])
    end
  end.to outp
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-f035ac6a147c5823444965beda36b66e545fc1f1600605159ca6d4f686acc418
Received 40699200 of 40699200 (100.0%), 60.3 MBs/sec
Cache Size: ~39 MB (40699200 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/d367ea6e-cf18-4f3f-bcaf-06342b5737a9/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-no-sorbet-linux-parallel-runtime-35920373927-1
Received 11345 of 11345 (100.0%), 0.1 MBs/sec
Cache Size: ~0 MB (11345 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/e8684534-5722-432e-9810-e692073d7be0/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
.................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv prepends default man directories in csh
...

Top 3 slowest examples (16.86 seconds, 4.1% of total time):
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    6.42 seconds ./test/cmd/upgrade_spec.rb:138
  brew shellenv prepends default man directories in pwsh
...
Randomized with seed 64055
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces

Failure/Error:
...
  end.to output("Warning: Calling method is deprecated! There is no replacement.\n").to_stderr

  expected block to output "Warning: Calling method is deprecated! There is no replacement.\n" to stderr, but output nothing
  Diff:
  @@ -1 +0,0 @@
  -Warning: Calling method is deprecated! There is no replacement.
F
##[error]Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location

Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

  (Utils::Output).opoo(*(any args))
      expected: 3 times with any arguments
      received: 0 times with any arguments
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces
...
       end.to output("Warning: Calling method is deprecated! There is no replacement.\n").to_stderr

       expected block to output "Warning: Calling method is deprecated! There is no replacement.\n" to stderr, but output nothing
       Diff:
       @@ -1 +0,0 @@
...

  2) Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location
     Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

       (Utils::Output).opoo(*(any args))
           expected: 3 times with any arguments
           received: 0 times with any arguments
     # ./test/utils/output_spec.rb:341:in 'block (4 levels) in <top (required)>'

...
Line Coverage: 79.39% (59309 / 74709)
Branch Coverage: 57.59% (17582 / 30529)
Tests Failed



Took 422 seconds (7:02)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (Linux)=success, analytics (macOS)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, bundle and services (macOS)=success, cask audit=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, syntax=success, tap syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=failure, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (Linux)=success, update-test (macOS)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-23T21:48:36Z head `8d3d0323ca`; merged 2026-09-23T22:03:31Z; removed 2026-09-23T22:03:31Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 41, 144 files
artefact matches in base files: `Library/Homebrew/test/utils/output_spec.rb`
#### Candidate partners (17: landed in (t_ci, group creation] + in flight ahead)
- #24078 [landed] 2026-09-23T21:16:06Z Merge pull request #24078 from Homebrew/deduplicate-deprecation-warnings — **matches: `Library/Homebrew/test/utils/output_spec.rb`**
- #24056 [landed] 2026-09-21T15:32:24Z Merge pull request #24056 from Homebrew/revert-23620-SMillerDev-patch-1 — 1 files, no match
- #24057 [landed] 2026-09-21T16:03:32Z Merge pull request #24057 from Homebrew/cask-reopen-environment — 2 files, no match
- #24049 [landed] 2026-09-21T16:50:04Z Merge pull request #24049 from Homebrew/advisory-record-reconciliation — 5 files, no match
- #24038 [landed] 2026-09-21T17:25:09Z Merge pull request #24038 from Homebrew/sandbox-package-processing — 39 files, no match
- #24059 [landed] 2026-09-21T18:02:24Z Merge pull request #24059 from Homebrew/SMillerDev-patch-1 — 1 files, no match
- #24061 [landed] 2026-09-22T12:37:08Z Merge pull request #24061 from rseleven/pkgconf-reinstall-source-build — 5 files, no match
- #24063 [landed] 2026-09-22T12:37:22Z Merge pull request #24063 from Homebrew/style-extensionless-scripts — 4 files, no match
- #24065 [landed] 2026-09-22T12:39:47Z Merge pull request #24065 from Homebrew/swift-cc — 1 files, no match
- #24067 [landed] 2026-09-22T14:35:53Z Merge pull request #24067 from kronikpillow/install-steps-sandbox-write-paths — 4 files, no match
- #24066 [landed] 2026-09-22T16:09:50Z Merge pull request #24066 from Homebrew/sandbox-git-identity — 3 files, no match
- #24076 [landed] 2026-09-23T16:04:25Z Merge pull request #24076 from Homebrew/dev-cmd-advisory-match-fix-test-style — 1 files, no match
- #24062 [landed] 2026-09-23T17:08:05Z Merge pull request #24062 from Homebrew/homebrew-user-access — 54 files, no match
- #24071 [landed] 2026-09-23T17:08:06Z Merge pull request #24071 from Homebrew/as-brew-user-mdm — 32 files, no match
- #24064 [landed] 2026-09-23T18:43:25Z Merge pull request #24064 from Homebrew/git-identity-agent-sandbox — 5 files, no match
- #24047 [landed] 2026-09-23T19:42:47Z Merge pull request #24047 from Homebrew/patch-remove — 6 files, no match
- #24080 [landed] 2026-09-23T20:54:50Z Merge pull request #24080 from Homebrew/relocate-split-prefixes — 3 files, no match

### 323. `Homebrew/brew#24082@2026-09-25T13:35:08Z`
- PR: https://github.com/Homebrew/brew/pull/24082 · removed 2026-09-25T13:35:08Z by github-merge-queue · admitted 2026-09-25T13:07:11Z · group head `40f67d79a265` · base `149b3cdfa81c`
- PR files (6): `Library/Homebrew/cask/artifact/abstract_uninstall.rb`, `Library/Homebrew/extend/os/mac/cask/artifact/abstract_uninstall.rb`, `Library/Homebrew/os/mac/ffi/libproc.rb`, `Library/Homebrew/test/cask/artifact/shared_examples/uninstall_zap.rb`, `Library/Homebrew/test/cask/artifact/uninstall_spec.rb`, `Library/Homebrew/test/os/mac/ffi/libproc_spec.rb`
- head at attempt `393236e9ccc6` (merge-group commit parent); t_ci 2026-09-25T10:44:28Z; head at next event `393236e9ccc6`; next event {'at': '2026-09-25T13:48:05Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-25T13:48:05Z head `393236e9cc` → merged
- final: MERGED head `393236e9ccc6` merged 2026-09-25T14:04:47Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/output_spec.rb`, `test/cmd/install_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/utils/output_spec.rb`
- base delta to merge commit: 115 files
#### Failing jobs
- **CI / tests (no Sorbet)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/36138988879/job/108083876359
  - annotation failure `.github`:410 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/output_spec.rb`:331 Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces

Failure/Error:
  expect do
    2.times do |i|
      Class.new { include Utils::Output::Mixin }.new
           .odeprecated("method", caller: ["formula.rb:12", "caller.rb:#{i}"])
    end
  end.to outp
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/output_spec.rb`:340 Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location

Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

  (Utils::Output).opoo(*(any args))
      expected: 3 times with any arguments
      received: 0 times with any arguments
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in csh

Skipped: csh is not installed
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-f035ac6a147c5823444965beda36b66e545fc1f1600605159ca6d4f686acc418
Received 40699200 of 40699200 (100.0%), 142.2 MBs/sec
Cache Size: ~39 MB (40699200 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/3844693b-569e-4392-b687-4bfe1147363a/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-no-sorbet-linux-parallel-runtime-36084984193-1
Received 11326 of 11326 (100.0%), 0.2 MBs/sec
Cache Size: ~0 MB (11326 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/3d55cd97-a728-4167-a513-d472309999ad/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv preserves Info directories in csh
...
Randomized with seed 45546
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location

Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

  (Utils::Output).opoo(*(any args))
      expected: 3 times with any arguments
      received: 0 times with any arguments
F
##[error]Utils::Output#odeprecated when deprecations are warnings warns once across receivers and backtraces

Failure/Error:
...
  end.to output("Warning: Calling method is deprecated! There is no replacement.\n").to_stderr

  expected block to output "Warning: Calling method is deprecated! There is no replacement.\n" to stderr, but output nothing
  Diff:
  @@ -1 +0,0 @@
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Utils::Output#odeprecated when deprecations are warnings warns for each distinct tap location
     Failure/Error: expect(described_class).to receive(:opoo).exactly(3).times

       (Utils::Output).opoo(*(any args))
           expected: 3 times with any arguments
           received: 0 times with any arguments
     # ./test/utils/output_spec.rb:341:in 'block (4 levels) in <top (required)>'

...
       end.to output("Warning: Calling method is deprecated! There is no replacement.\n").to_stderr

       expected block to output "Warning: Calling method is deprecated! There is no replacement.\n" to stderr, but output nothing
       Diff:
       @@ -1 +0,0 @@
...
  Homebrew::Cmd::InstallCmd when installing HEAD installs a HEAD Formula
    6.74 seconds ./test/cmd/install_spec.rb:617
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    6.6 seconds ./test/cmd/upgrade_spec.rb:138
  Homebrew::DevCmd::Bottle builds a bottle for the given Formula
...
Branch Coverage: 57.58% (17580 / 30529)
Stopped processing SimpleCov as a previous error not related to SimpleCov has been detected
Tests Failed



Took 443 seconds (7:23)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/1e34f2e2acaa766b7efacb8c26352e6abbb023f9/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-25T13:48:05Z head `393236e9cc`; removed 2026-09-25T14:04:46Z merged; merged 2026-09-25T14:04:47Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 50, 149 files
artefact matches in base files: `Library/Homebrew/test/utils/output_spec.rb`
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #24087 [in_flight]   — 1 files, no match
- #24087 [landed] 2026-09-25T13:06:20Z Merge pull request #24087 from Homebrew/dependabot/uv/Library/Homebrew/formula-analytics/uv-2a4a739b48 — 1 files, no match

### 324. `Homebrew/brew#24132@2026-09-30T16:30:06Z`
- PR: https://github.com/Homebrew/brew/pull/24132 · removed 2026-09-30T16:30:06Z by github-merge-queue · admitted 2026-09-30T16:18:00Z · group head `f65d954f1f6d` · base `6547679d0548`
- PR files (2): `Library/Homebrew/sandbox.rb`, `Library/Homebrew/test/sandbox_shared_spec.rb`
- head at attempt `ee465629b655` (merge-group commit parent); t_ci 2026-09-30T07:55:43Z; head at next event `ee465629b655`; next event {'at': '2026-09-30T16:37:35Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-30T16:37:35Z head `ee465629b6` → merged
- final: MERGED head `ee465629b655` merged 2026-09-30T16:55:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/exec_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `test/cmd/exec_spec.rb`, `test/support/helper/spec/shared_context/integration_test.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (no Sorbet)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/36743211876/job/109982692220
  - annotation failure `.github`:404 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/exec_spec.rb`:134 Homebrew::Cmd::Exec exec runs commands in formula environments and supports the x alias


  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-0fda24ff487d257b5b96694d1ce6f0348cb11ab713cfda190da11a2932e1ccf4
Received 0 of 40803154 (0.0%), 0.0 MBs/sec
Received 40803154 of 40803154 (100.0%), 25.5 MBs/sec
Cache Size: ~39 MB (40803154 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/f02bedf6-07c5-4617-af3c-78f642fca923/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-no-sorbet-linux-parallel-runtime-36736427220-1
Received 11366 of 11366 (100.0%), 0.0 MBs/sec
Cache Size: ~0 MB (11366 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/085b5e2a-677b-49de-8d58-9b2d6f27a1c0/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
...............................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv prepends default man directories in fish
...
Randomized with seed 41890
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::Cmd::Exec exec runs commands in formula environments and supports the x alias


................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::Cmd::Exec exec runs commands in formula environments and supports the x alias
...
     1.1) Failure/Error:
            expect(brew_sh("x", executable_name, brew_sh_env))
Tests Failed
              .to be_a_success

            expected #<Process::Status: pid 47452 exit 1> to be a success
          # ./test/cmd/exec_spec.rb:145:in 'block (4 levels) in <top (required)>'
          # ./test/cmd/exec_spec.rb:146:in 'block (3 levels) in <top (required)>'
...
            )

               expected block to output "active-version\n" to stdout, but output nothing

            ...and:

               expected block to output "" to stderr, but output "Error: No Homebrew formula found for `test-executable-tool`.\n"
            Diff for (output "active-version\n" to stdout):
            @@ -1 +0,0 @@
...
            Diff for (output "" to stderr):
            @@ -0,0 +1 @@
            +Error: No Homebrew formula found for `test-executable-tool`.
          # ./test/cmd/exec_spec.rb:146:in 'block (3 levels) in <top (required)>'
          # ./test/support/helper/spec/shared_context/integration_test.rb:317:in 'block (2 levels) in <top (required)>'
...

Took 441 seconds (7:21)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, copilot-pull-request-reviewer=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-30T16:37:35Z head `ee465629b6`; merged 2026-09-30T16:55:35Z; removed 2026-09-30T16:55:35Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 9, 8 files
artefact matches in base files: none
#### Candidate partners (4: landed in (t_ci, group creation] + in flight ahead)
- #24128 [in_flight]   — 3 files, no match
- #24134 [landed] 2026-09-30T12:53:13Z Merge pull request #24134 from hyuraku/cask-gain-permissions-symlink — 2 files, no match
- #24130 [landed] 2026-09-30T15:08:22Z Merge pull request #24130 from Homebrew/schema-update — 3 files, no match
- #24128 [landed] 2026-09-30T16:16:37Z Merge pull request #24128 from gritse/sandbox-git-login-keychain — 3 files, no match

### 325. `Homebrew/brew#24133@2026-10-01T08:36:05Z`
- PR: https://github.com/Homebrew/brew/pull/24133 · removed 2026-10-01T08:36:05Z by github-merge-queue · admitted 2026-10-01T08:23:08Z · group head `c6a1b7681fec` · base `6d50b44108f1`
- PR files (3): `docs/Homebrew-Governance.md`, `docs/Homebrew-Leadership-Responsibilities.md`, `docs/_layouts/base.html`
- head at attempt `17516b2928a8` (merge-group commit parent); t_ci 2026-10-01T08:07:48Z; head at next event `17516b2928a8`; next event {'at': '2026-10-01T09:22:55Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-01T09:22:55Z head `17516b2928` → failed_checks; 2026-10-01T09:31:29Z head `17516b2928` → merged
- final: MERGED head `17516b2928a8` merged 2026-10-01T09:49:25Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/cmd/install_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/36835981171/job/110283381804
  - annotation failure `.github`:163 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/cmd/install_spec.rb`:344 Homebrew::Cmd::InstallCmd prints the install dry-run plan once without asking

Failure/Error:
  expect { described_class.new(["--formula", "--dry-run", "onlyball"]).run }.to output(<<~EOS).to_stdout
    ==> Would install 1 formula:
    onlyball 1.0
  EOS

  expected block to output "==> Would instal
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
font-xmind
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
highball: Tool to run Windows games
...
##[endgroup]
Cache hit for: macos-26-tests-rubygems-0fda24ff487d257b5b96694d1ce6f0348cb11ab713cfda190da11a2932e1ccf4
Received 0 of 45509324 (0.0%), 0.0 MBs/sec
Received 45509324 of 45509324 (100.0%), 23.0 MBs/sec
Cache Size: ~43 MB (45509324 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/48a7da14-bf61-49b7-b946-83406884b3be/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 59799
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::Cmd::InstallCmd prints the install dry-run plan once without asking

Failure/Error:
...
  EOS

  expected block to output "==> Would install 1 formula:\nonlyball 1.0\n" to stdout, but output "==> Would install 1 formula:\nonlyball 1.0\n==> Caveats\n==> with-caveats\nHere are some things you might want to know.\n\nCask token: with-caveats\n\nCustom text via puts followed by DSL-generated text:\nTo use with-caveats, you may need to add the /custom/path/bin directory\nto your PATH environment 
  Diff:
  @@ -1,2 +1,12 @@
...
...............................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::Cmd::InstallCmd prints the install dry-run plan once without asking
...
       EOS

       expected block to output "==> Would install 1 formula:\nonlyball 1.0\n" to stdout, but output "==> Would install 1 formula:\nonlyball 1.0\n==> Caveats\n==> with-caveats\nHere are some things you might want to know.\n\nCask token: with-caveats\n\nCustom text via puts followed by DSL-generated text:\nTo use with-caveats, you may need to add the /custom/path/bin directory\nto your PATH environ
       Diff:
       @@ -1,2 +1,12 @@
...
       +Cask token: with-caveats
       +
Tests Failed
       +Custom text via puts followed by DSL-generated text:
       +To use with-caveats, you may need to add the /custom/path/bin directory
...

Took 631 seconds (10:31)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendor-gems=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-01T09:22:55Z head `17516b2928`; removed 2026-10-01T09:30:41Z failed_checks; added 2026-10-01T09:31:29Z head `17516b2928`; removed 2026-10-01T09:49:24Z merged; merged 2026-10-01T09:49:25Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 5, 5 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #24142 [in_flight]   — 2 files, no match
- #24142 [landed] 2026-10-01T08:16:12Z Merge pull request #24142 from Homebrew/advisory-legacy-pypi-urls — 2 files, no match

### 326. `Homebrew/brew#24133@2026-10-01T09:30:41Z`
- PR: https://github.com/Homebrew/brew/pull/24133 · removed 2026-10-01T09:30:41Z by github-merge-queue · admitted 2026-10-01T09:22:55Z · group head `dcfbdeed292e` · base `6d50b44108f1`
- PR files (3): `docs/Homebrew-Governance.md`, `docs/Homebrew-Leadership-Responsibilities.md`, `docs/_layouts/base.html`
- head at attempt `17516b2928a8` (merge-group commit parent); t_ci 2026-10-01T08:07:48Z; head at next event `17516b2928a8`; next event {'at': '2026-10-01T09:31:29Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-01T09:31:29Z head `17516b2928` → merged
- final: MERGED head `17516b2928a8` merged 2026-10-01T09:49:25Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/cmd/install_spec.rb`, `test/cask/upgrade_spec.rb`, `test/cmd/log_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/36842385821/job/110304291711
  - annotation failure `.github`:163 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/cmd/install_spec.rb`:344 Homebrew::Cmd::InstallCmd prints the install dry-run plan once without asking

Failure/Error:
  expect { described_class.new(["--formula", "--dry-run", "onlyball"]).run }.to output(<<~EOS).to_stdout
    ==> Would install 1 formula:
    onlyball 1.0
  EOS

  expected block to output "==> Would instal
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
font-xmind
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
highball: Tool to run Windows games
...
##[endgroup]
Cache hit for: macos-26-tests-rubygems-0fda24ff487d257b5b96694d1ce6f0348cb11ab713cfda190da11a2932e1ccf4
Received 45509324 of 45509324 (100.0%), 62.0 MBs/sec
Cache Size: ~43 MB (45509324 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/1da6e1a3-031a-4249-9bc2-d3b9528bdadb/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 2495
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::Cmd::InstallCmd prints the install dry-run plan once without asking

Failure/Error:
...
  EOS

  expected block to output "==> Would install 1 formula:\nonlyball 1.0\n" to stdout, but output "==> Would install 1 formula:\nonlyball 1.0\n==> Caveats\n==> with-caveats\nHere are some things you might want to know.\n\nCask token: with-caveats\n\nCustom text via puts followed by DSL-generated text:\nTo use with-caveats, you may need to add the /custom/path/bin directory\nto your PATH environment 
  Diff:
  @@ -1,2 +1,12 @@
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::Cmd::InstallCmd prints the install dry-run plan once without asking
     Failure/Error:
       expect { described_class.new(["--formula", "--dry-run", "onlyball"]).run }.to output(<<~EOS).to_stdout
Tests Failed
         ==> Would install 1 formula:
         onlyball 1.0
       EOS

       expected block to output "==> Would install 1 formula:\nonlyball 1.0\n" to stdout, but output "==> Would install 1 formula:\nonlyball 1.0\n==> Caveats\n==> with-caveats\nHere are some things you might want to know.\n\nCask token: with-caveats\n\nCustom text via puts followed by DSL-generated text:\nTo use with-caveats, you may need to add the /custom/path/bin directory\nto your PATH environ
       Diff:
       @@ -1,2 +1,12 @@
...
  Homebrew::Cmd::Log shows the Git log for a given Formula and Cask
    3.34 seconds ./test/cmd/log_spec.rb:10
  Cask::Upgrade when an upgrade failed does not restore the old Cask if the upgrade failed pre-install
    3.32 seconds ./test/cask/upgrade_spec.rb:910

...

Took 368 seconds (6:08)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendor-gems=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-01T09:31:29Z head `17516b2928`; removed 2026-10-01T09:49:24Z merged; merged 2026-10-01T09:49:25Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 5, 5 files
artefact matches in base files: none
#### Candidate partners (1: landed in (t_ci, group creation] + in flight ahead)
- #24142 [landed] 2026-10-01T08:16:12Z Merge pull request #24142 from Homebrew/advisory-legacy-pypi-urls — 2 files, no match

### 327. `Homebrew/brew#24146@2026-10-01T13:27:01Z`
- PR: https://github.com/Homebrew/brew/pull/24146 · removed 2026-10-01T13:27:01Z by github-merge-queue · admitted 2026-10-01T13:21:44Z · group head `6a15a8f649fe` · base `56fd5b3bfb4b`
- PR files (2): `Library/Homebrew/cask/caskroom.rb`, `Library/Homebrew/test/cask/caskroom_spec.rb`
- head at attempt `d691306efb23` (merge-group commit parent); t_ci 2026-10-01T10:21:00Z; head at next event `d691306efb23`; next event {'at': '2026-10-01T13:46:16Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-01T13:46:16Z head `d691306efb` → merged
- final: MERGED head `d691306efb23` merged 2026-10-01T14:01:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh`
- base delta to merge commit: 5 files
#### Failing jobs
- **CI / bundle and services (macOS)** [failure, attempt 1] failed steps ['Run brew bundle and brew services integration tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/36868162720/job/110389612479
  - annotation failure `.github`:246 Process completed with exit code 1.
  - annotation failure `.github`:108 rectangle: Download failed for rectangle.
  - annotation failure `.github`:90 Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.2/Rectangle2.0.2.dmg
curl: (56) The requested URL returned error: 504
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
font-xmind
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
highball: Tool to run Windows games
...
✔︎ Cask 1password-cli (2.39.0)
✘ Cask rectangle (2.0.2)
##[error]Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.2/Rectangle2.0.2.dmg
curl: (56) The requested URL returned error: 504
==> Installing dependencies for git: pcre2, json-c, libunistring and gettext
==> Installing git dependency: pcre2
...
==> Pouring git--2.56.0.arm64_tahoe.bottle.tar.gz
🍺  /opt/homebrew/Cellar/git/2.56.0: 1,735 files, 66.3MB
##[error]rectangle: Download failed for rectangle.
==> Installing Cask 1password-cli
==> Linking Binary 'op' to '/opt/homebrew/bin/op'
...
The Tcl/Tk GUIs (e.g. gitk, git-gui) are now in the `git-gui` formula.
Subversion interoperability (git-svn) is now in the `git-svn` formula.
Installing rectangle has failed!
Installing visual-studio-code. It is not currently installed.
==> Fetching downloads for: visual-studio-code
...
Unlinking postgresql@15 formula.
Unlinking /opt/homebrew/Cellar/postgresql@15/15.19... 1601 symlinks removed.
`brew bundle` failed! 1 Brewfile dependency failed to install
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/848c272c7bfe984a197bd4d16383f4c106ec61e6/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-01T13:46:16Z head `d691306efb`; removed 2026-10-01T14:01:05Z merged; merged 2026-10-01T14:01:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 328. `Homebrew/brew#24161@2026-10-04T03:28:34Z`
- PR: https://github.com/Homebrew/brew/pull/24161 · removed 2026-10-04T03:28:34Z by github-merge-queue · admitted 2026-10-04T03:23:26Z · group head `3eb928bd31f8` · base `1299da92f98e`
- PR files (3): `Library/Homebrew/test/vulns/match_spec.rb`, `Library/Homebrew/vulns/match.rb`, `docs/Advisory-Matching.md`
- head at attempt `6bb7f1c9d66c` (merge-group commit parent); t_ci 2026-10-04T00:05:07Z; head at next event `6bb7f1c9d66c`; next event {'at': '2026-10-04T03:30:38Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-04T03:30:38Z head `6bb7f1c9d6` → merged
- final: MERGED head `6bb7f1c9d66c` merged 2026-10-04T03:46:33Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **Docker / docker (x86_64 Ubuntu 24.04)** [failure, attempt 1] failed steps ['Build Docker image'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/37173954437/job/111352590002
  - annotation failure `.github`:2092 buildx failed with: failed to build: failed to solve: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linux
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
#11 11.40 Initializing machine ID from random generator.

#11 11.41 /usr/lib/tmpfiles.d/systemd-network.conf:10: Failed to resolve user 'systemd-network': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd-network.conf:11: Failed to resolve user 'systemd-network': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd-network.conf:12: Failed to resolve user 'systemd-network': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd-network.conf:13: Failed to resolve user 'systemd-network': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd.conf:22: Failed to resolve group 'systemd-journal': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd.conf:23: Failed to resolve group 'systemd-journal': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd.conf:28: Failed to resolve group 'systemd-journal': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd.conf:29: Failed to resolve group 'systemd-journal': No such process

#11 11.41 /usr/lib/tmpfiles.d/systemd.conf:30: Failed to resolve group 'systemd-journal': No such process

#11 11.42 Creating group 'systemd-journal' with GID 999.
...
#11 18.93 invoke-rc.d: could not determine current runlevel
#11 18.93 invoke-rc.d: policy-rc.d denied execution of force-reload.
#11 18.94 Failed to open connection to "system" message bus: Failed to connect to socket /run/dbus/system_bus_socket: No such file or directory
#11 18.99 Created symlink /etc/systemd/user/sockets.target.wants/pk-debconf-helper.socket → /usr/lib/systemd/user/pk-debconf-helper.socket.

...
#11 51.15 Purging configuration files for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.9) ...
#11 51.16 Purging configuration files for dbus (1.14.10-4ubuntu4.1) ...
#11 51.16 rmdir: failed to remove '/var/run/dbus': Directory not empty
#11 51.16 rmdir: failed to remove '/var/lib/dbus': No such file or directory
#11 51.17 Purging configuration files for xml-core (0.19) ...
#11 51.18 dpkg: warning: while removing xml-core, directory '/etc/xml' not empty so not removed
...
#15 13.28 https://rubygems.org/quick/Marshal.4.8/yard-0.9.45.gemspec.rz (Connection reset
#15 13.28 by peer - SSL_connect)
#15 13.45 Error: failed to run `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/vendor/portable-ruby/4.0.7/bin/bundle install`!
#15 ERROR: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .linuxbrew/Homebrew remote set-url origin https://github.com/Homebrew/brew   && git -C .linuxbrew/Homebrew fetch orig
------
 > [stage-0 7/7] RUN --mount=type=cache,target=/home/linuxbrew/.cache,uid="1000"   --mount=type=cache,target=/home/linuxbrew/.bundle,uid="1000"   mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .l
...
13.28 https://rubygems.org/quick/Marshal.4.8/yard-0.9.45.gemspec.rz (Connection reset
13.28 by peer - SSL_connect)
13.45 Error: failed to run `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/vendor/portable-ruby/4.0.7/bin/bundle install`!
------
Dockerfile:88
...
 109 |     
--------------------
ERROR: failed to build: failed to solve: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .linuxbrew/Homebrew remote set-url origin https://github.com/Homebrew/brew   && git -C 
##[group]Reference
builder-f28341f2-a0d7-40d9-b5f7-af62726d00ce/builder-f28341f2-a0d7-40d9-b5f7-af62726d00ce0/dj0fpq8w3spilpq12l5fk2rt8
...
Build summary supported!
##[endgroup]
##[error]buildx failed with: failed to build: failed to solve: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .linuxbrew/Homebrew remote set-url origin https://github.com/Home
Post job cleanup.
##[group]Generating build summary
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-04T03:30:38Z head `6bb7f1c9d6`; removed 2026-10-04T03:46:32Z merged; merged 2026-10-04T03:46:33Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 3 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 329. `Homebrew/brew#24192@2026-10-08T01:19:06Z`
- PR: https://github.com/Homebrew/brew/pull/24192 · removed 2026-10-08T01:19:06Z by github-merge-queue · admitted 2026-10-08T01:13:19Z · group head `b4221eedf2ac` · base `8d493213f343`
- PR files (7): `Library/Homebrew/cmd/missing.rb`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/extend/os/mac/test_bot.rb`, `Library/Homebrew/missing.rb`, `Library/Homebrew/test/cmd/doctor_spec.rb`, `Library/Homebrew/test/cmd/exec_spec.rb`, `Library/Homebrew/test/test_bot/test_cleanup_spec.rb`
- head at attempt `5e2e674f199b` (merge-group commit parent); t_ci 2026-10-07T18:49:23Z; head at next event `5e2e674f199b`; next event {'at': '2026-10-08T07:45:15Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-08T07:45:15Z head `5e2e674f19` → failed_checks; 2026-10-08T09:10:08Z head `5e2e674f19` → failed_checks; 2026-10-08T10:25:21Z head `16ca6fcecf` → merged
- final: MERGED head `16ca6fcecf8e` merged 2026-10-08T10:42:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / test-bot (macOS arm64)** [failure, attempt 1] failed steps ['Run brew test-bot --only-setup'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/37711848868/job/113099907264
  - annotation failure `.github`:67 Process completed with exit code 1.
  - annotation warning `.github`:58 Some installed formulae or casks are missing dependencies.
Run `brew missing` for more details.

You should `brew install` the missing dependencies:
  brew install ca-certificates lz4 mpdecimal openssl@3 python@3.14 readline sqlite xz zstd
  - annotation warning `.github`:336 Skipping glib: most recent version 2.90.1 not installed
  - annotation warning `.github`:331 Skipping git: most recent version 2.56.0 not installed
  - annotation warning `.github`:326 Skipping gh: most recent version 2.102.0 not installed
  - annotation warning `.github`:305 Skipping cryptography: most recent version 50.0.2 not installed
  - annotation warning `.github`:302 Skipping cmake: most recent version 4.4.4 not installed
  - annotation warning `.github`:293 Skipping cairo: most recent version 1.18.6 not installed
```text
font-xmind
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
hagimimonitordirect: Menu bar monitor for system performance and hardware
...
Rosetta 2: false
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...

##[endgroup]
Error: 1 failed step!
brew doctor
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-08T07:45:15Z head `5e2e674f19`; removed 2026-10-08T07:49:59Z failed_checks; added 2026-10-08T09:10:08Z head `5e2e674f19`; removed 2026-10-08T09:14:59Z failed_checks; added 2026-10-08T10:25:21Z head `16ca6fcecf`; removed 2026-10-08T10:42:34Z merged; merged 2026-10-08T10:42:35Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 330. `Homebrew/brew#24192@2026-10-08T07:49:59Z`
- PR: https://github.com/Homebrew/brew/pull/24192 · removed 2026-10-08T07:49:59Z by github-merge-queue · admitted 2026-10-08T07:45:15Z · group head `bf6a18292998` · base `8d493213f343`
- PR files (7): `Library/Homebrew/cmd/missing.rb`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/extend/os/mac/test_bot.rb`, `Library/Homebrew/missing.rb`, `Library/Homebrew/test/cmd/doctor_spec.rb`, `Library/Homebrew/test/cmd/exec_spec.rb`, `Library/Homebrew/test/test_bot/test_cleanup_spec.rb`
- head at attempt `5e2e674f199b` (merge-group commit parent); t_ci 2026-10-07T18:49:23Z; head at next event `5e2e674f199b`; next event {'at': '2026-10-08T09:10:08Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-08T09:10:08Z head `5e2e674f19` → failed_checks; 2026-10-08T10:25:21Z head `16ca6fcecf` → merged
- final: MERGED head `16ca6fcecf8e` merged 2026-10-08T10:42:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / test-bot (macOS arm64)** [failure, attempt 1] failed steps ['Run brew test-bot --only-setup'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/37745425702/job/113206357869
  - annotation failure `.github`:67 Process completed with exit code 1.
  - annotation warning `.github`:58 Some installed formulae or casks are missing dependencies.
Run `brew missing` for more details.

You should `brew install` the missing dependencies:
  brew install ca-certificates lz4 mpdecimal openssl@3 python@3.14 readline sqlite xz zstd
  - annotation warning `.github`:337 Skipping glib: most recent version 2.90.1 not installed
  - annotation warning `.github`:332 Skipping git: most recent version 2.56.0 not installed
  - annotation warning `.github`:327 Skipping gh: most recent version 2.102.0 not installed
  - annotation warning `.github`:306 Skipping cryptography: most recent version 50.0.2 not installed
  - annotation warning `.github`:303 Skipping cmake: most recent version 4.4.4 not installed
  - annotation warning `.github`:294 Skipping cairo: most recent version 1.18.6 not installed
```text
trealla-prolog: Compact and efficient ISO Prolog interpreter written in plain old C
tunnelite: Secure tunneling to local applications
typdiff: Diff tool that generates Typst documents highlighting differences between inputs
unixcw: Morse code tutor and command-line tools
vcfexpress: Filter and format VCF/BCF files with Lua expressions
...
font-xmind
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
hagimimonitordirect: Menu bar monitor for system performance and hardware
...
Rosetta 2: false
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...

##[endgroup]
Error: 1 failed step!
brew doctor
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-08T09:10:08Z head `5e2e674f19`; removed 2026-10-08T09:14:59Z failed_checks; added 2026-10-08T10:25:21Z head `16ca6fcecf`; removed 2026-10-08T10:42:34Z merged; merged 2026-10-08T10:42:35Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 331. `Homebrew/brew#24192@2026-10-08T09:14:59Z`
- PR: https://github.com/Homebrew/brew/pull/24192 · removed 2026-10-08T09:14:59Z by github-merge-queue · admitted 2026-10-08T09:10:08Z · group head `baf581c9a112` · base `8d493213f343`
- PR files (7): `Library/Homebrew/cmd/missing.rb`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/extend/os/mac/test_bot.rb`, `Library/Homebrew/missing.rb`, `Library/Homebrew/test/cmd/doctor_spec.rb`, `Library/Homebrew/test/cmd/exec_spec.rb`, `Library/Homebrew/test/test_bot/test_cleanup_spec.rb`
- head at attempt `5e2e674f199b` (merge-group commit parent); t_ci 2026-10-07T18:49:23Z; head at next event `16ca6fcecf8e`; next event {'at': '2026-10-08T10:25:21Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-08T10:25:21Z head `16ca6fcecf` → merged
- final: MERGED head `16ca6fcecf8e` merged 2026-10-08T10:42:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / test-bot (macOS arm64)** [failure, attempt 1] failed steps ['Run brew test-bot --only-setup'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/37754807583/job/113237439045
  - annotation failure `.github`:67 Process completed with exit code 1.
  - annotation warning `.github`:58 Some installed formulae or casks are missing dependencies.
Run `brew missing` for more details.

You should `brew install` the missing dependencies:
  brew install ca-certificates lz4 mpdecimal openssl@3 python@3.14 readline sqlite xz zstd
  - annotation warning `.github`:337 Skipping glib: most recent version 2.90.1 not installed
  - annotation warning `.github`:332 Skipping git: most recent version 2.56.0 not installed
  - annotation warning `.github`:327 Skipping gh: most recent version 2.102.0 not installed
  - annotation warning `.github`:306 Skipping cryptography: most recent version 50.0.2 not installed
  - annotation warning `.github`:303 Skipping cmake: most recent version 4.4.4 not installed
  - annotation warning `.github`:294 Skipping cairo: most recent version 1.18.6 not installed
```text
trealla-prolog: Compact and efficient ISO Prolog interpreter written in plain old C
tunnelite: Secure tunneling to local applications
typdiff: Diff tool that generates Typst documents highlighting differences between inputs
unixcw: Morse code tutor and command-line tools
vcfexpress: Filter and format VCF/BCF files with Lua expressions
...
font-xmind
ghostex: Workspace for running and reviewing multiple CLI coding agents
gitdifferent: Git client built around a three-way merge tool
gloomberb: Finance terminal
hagimimonitordirect: Menu bar monitor for system performance and hardware
...
Rosetta 2: false
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...

##[endgroup]
Error: 1 failed step!
brew doctor
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-10-08T10:08:50Z commit `16ca6fcecf` parents=1 Fix macOS test-bot cask dependency failures — files: `Library/Homebrew/cmd/missing.rb`, `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/extend/os/mac/test_bot.rb`, `Library/Homebrew/missing.rb`, `Library/Homebrew/test/cmd/doctor_spec.rb`, `Library/Homebrew/test/test_bot/test_cleanup_spec.rb`
#### Later queue events
added 2026-10-08T10:25:21Z head `16ca6fcecf`; removed 2026-10-08T10:42:34Z merged; merged 2026-10-08T10:42:35Z
#### Comments (removal → next admission or +7 d)
- 2026-10-08T10:09:25Z **MikeMcQuaid** (MEMBER): Cherry-picked in a fix for the CI failures.
- 2026-10-08T10:16:15Z **coderabbitai** (CONTRIBUTOR):  ⏎  ⏎ <details> ⏎ <summary>🔇 Additional comments (6)</summary><blockquote> ⏎  ⏎ <details> ⏎ <summary>Library/Homebrew/missing.rb (1)</summary><blockquote> ⏎  ⏎ `11-15`: LGTM! ⏎  ⏎ <!-- cr-comment:v1:d3bc799b4d85bf9c02f521da --> ⏎  ⏎ </blockquote></details> ⏎ <details> ⏎ <summary>Library/Homebrew/cmd/missing.rb (1)</summary><blockquote> ⏎  ⏎ `36-43`: LGTM! ⏎  ⏎ <!-- cr-comment:v1:4fd65bcca9e13b640242dccd --> ⏎  ⏎ </blockquote></details> ⏎ <details> ⏎ <summary>Library/Homebrew/diagnostic.rb (1)</summary><blockquote> ⏎  ⏎ `999-1005`: LGTM! ⏎  ⏎ <!-- cr-comment:v1:629f002de76604acb1d4200e --> ⏎  ⏎ </blockquote></details> ⏎ <details> ⏎ <summary>Library/Homebrew/extend/os/mac/test_bot.rb (1)</summary><blockquote> ⏎  ⏎ `60-60`: **🩺 Stability & Availability** ⏎  ⏎ The non-GitHub cleanup path is no
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 332. `Homebrew/brew#24191@2026-10-08T16:34:23Z`
- PR: https://github.com/Homebrew/brew/pull/24191 · removed 2026-10-08T16:34:23Z by github-merge-queue · admitted 2026-10-08T16:18:24Z · group head `a2511dc53d18` · base `90de27432a5c`
- PR files (4): `Library/Homebrew/cask/quarantine.rb`, `Library/Homebrew/cask/upgrade.rb`, `Library/Homebrew/test/cask/quarantine_spec.rb`, `Library/Homebrew/test/cask/upgrade_spec.rb`
- head at attempt `063123921aec` (merge-group commit parent); t_ci 2026-10-07T18:46:53Z; head at next event `063123921aec`; next event {'at': '2026-10-08T17:20:16Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-08T17:20:16Z head `063123921a` → merged
- final: MERGED head `063123921aec` merged 2026-10-08T17:36:41Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (load-only macOS)** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/Homebrew/brew/actions/runs/37807768562/job/113416434913
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-08T17:20:16Z head `063123921a`; merged 2026-10-08T17:36:41Z; removed 2026-10-08T17:36:41Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 7, 12 files
artefact matches in base files: none
#### Candidate partners (4: landed in (t_ci, group creation] + in flight ahead)
- #24180 [in_flight]   — 4 files, no match
- #24192 [landed] 2026-10-08T10:25:21Z Merge pull request #24192 from Homebrew/exec-test-isolation — 7 files, no match
- #24196 [landed] 2026-10-08T15:50:57Z Merge pull request #24196 from Homebrew/ignore-ubuntu-release-link — 1 files, no match
- #24180 [landed] 2026-10-08T16:15:42Z Merge pull request #24180 from Homebrew/require-core-test-resources — 4 files, no match

### 333. `Homebrew/brew#24249@2026-10-14T16:51:44Z`
- PR: https://github.com/Homebrew/brew/pull/24249 · removed 2026-10-14T16:51:44Z by github-merge-queue · admitted 2026-10-14T16:45:16Z · group head `12c811232337` · base `c6c18a4c2ea1`
- PR files (4): `Library/Homebrew/extend/ENV/shared.rb`, `Library/Homebrew/extend/ENV/state.rb`, `Library/Homebrew/extend/ENV/super.rb`, `Library/Homebrew/test/ENV_spec.rb`
- head at attempt `70b274d8b4aa` (merge-group commit parent); t_ci 2026-10-13T20:56:21Z; head at next event `70b274d8b4aa`; next event {'at': '2026-10-14T16:57:16Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-14T16:57:16Z head `70b274d8b4` → merged
- final: MERGED head `70b274d8b4aa` merged 2026-10-14T17:19:28Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/npm_spec.rb`, `test/bundle/installer_spec.rb`, `test/cmd/upgrade_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (Linux, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/38600795988/job/115979218992
  - annotation failure `.github`:159 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/npm_spec.rb`:282 Homebrew::Bundle::Npm installing when npm is installed when package is installed when package is outdated batches upgrades and new installs with the appropriate messages

Failure/Error:
  expect { Homebrew::Bundle::Installer.install!(entries, quiet: true) }
    .to output("Upgrading vercel\nInstalli
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-dc96c95d64d93ce7f973e58b44c4f1ca6ab8c19d42de657e4b452bb8ad2b4815
Received 40786272 of 40786272 (100.0%), 39.0 MBs/sec
Cache Size: ~39 MB (40786272 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/9600d540-0ef3-40d7-8d0f-089c68af212f/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
  Homebrew::Bundle::Installer native extension batches delegates entries to an extension that registers batch support
    9.87 seconds ./test/bundle/installer_spec.rb:498
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    6.24 seconds ./test/cmd/upgrade_spec.rb:138
  Homebrew::DevCmd::Bottle builds a bottle for the given Formula
...
Randomized with seed 53638
......................................................................................................................................................................................................................................................................................................................F
##[error]Homebrew::Bundle::Npm installing when npm is installed when package is installed when package is outdated batches upgrades and new installs with the appropriate messages

Failure/Error:
...
  #<InstanceDouble(Tap) (anonymous)> was originally created in one example but has leaked into another example and can no longer be used. rspec-mocks' doubles are designed to only last for one example, and you need to create a new one in each example you wish to use it for.
................................................................................................................................................................................................................................................................................................................................................................................................................
Tests Failed

Failures:

  1) Homebrew::Bundle::Npm installing when npm is installed when package is installed when package is outdated batches upgrades and new installs with the appropriate messages
...

Took 320 seconds (5:20)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/e99025eb970cfa124b8284a35463d87426917478/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-14T16:57:16Z head `70b274d8b4`; merged 2026-10-14T17:19:28Z; removed 2026-10-14T17:19:28Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 16, 16 files
artefact matches in base files: `Library/Homebrew/test/bundle/npm_spec.rb`
#### Candidate partners (9: landed in (t_ci, group creation] + in flight ahead)
- #24254 [landed] 2026-10-14T13:14:12Z Merge pull request #24254 from Homebrew/bundle-upgrade-npm — **matches: `Library/Homebrew/test/bundle/npm_spec.rb`**
- #24260 [in_flight]   — 2 files, no match
- #24244 [landed] 2026-10-13T23:13:51Z Merge pull request #24244 from Homebrew/cask_ci_ignore_apple_apps — 2 files, no match
- #24252 [landed] 2026-10-14T00:28:03Z Merge pull request #24252 from Homebrew/sponsors-maintainers-man-completions — 1 files, no match
- #24256 [landed] 2026-10-14T13:42:22Z Merge pull request #24256 from Homebrew/unified_guidelines — 6 files, no match
- #24253 [landed] 2026-10-14T13:42:57Z Merge pull request #24253 from Homebrew/sync-shared-config — 1 files, no match
- #24258 [landed] 2026-10-14T14:00:09Z Merge pull request #24258 from HaraldNordgren/info-build-deps-no-bottle — 2 files, no match
- #24259 [landed] 2026-10-14T15:18:00Z Merge pull request #24259 from Homebrew/sync-shared-config — 1 files, no match
- #24260 [landed] 2026-10-14T16:31:31Z Merge pull request #24260 from Homebrew/approved_review_end_date — 2 files, no match

### 334. `Homebrew/brew#24305@2026-10-20T08:12:05Z`
- PR: https://github.com/Homebrew/brew/pull/24305 · removed 2026-10-20T08:12:05Z by github-merge-queue · admitted 2026-10-20T07:55:58Z · group head `37d982e7fd5d` · base `a259f5f505ef`
- PR files (7): `Library/Homebrew/test/sandbox_operation_spec.rb`, `Library/Homebrew/test/unpack_strategy/p7zip_spec.rb`, `Library/Homebrew/test/unpack_strategy/path_spec.rb`, `Library/Homebrew/test/unpack_strategy/zip_spec.rb`, `Library/Homebrew/unpack_strategy/p7zip.rb`, `Library/Homebrew/unpack_strategy/path.rb`, `Library/Homebrew/unpack_strategy/zip.rb`
- head at attempt `bc5bf656d37e` (merge-group commit parent); t_ci 2026-10-20T05:56:50Z; head at next event `bc5bf656d37e`; next event {'at': '2026-10-20T10:37:37Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-20T10:37:37Z head `bc5bf656d3` → merged
- final: MERGED head `bc5bf656d37e` merged 2026-10-20T10:53:42Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/eb02c69dbabdb66ff183c614f4ce7ab3c077592c/setup-homebrew/post.sh`, `home/runner/.cache/Homebrew/api/formula.jws.json`
- base delta to merge commit: 4 files
#### Failing jobs
- **CI / test-bot (Linux containerless)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/39389835423/job/118519112229
  - annotation failure `.github`:99 Process completed with exit code 1.
  - annotation failure `.github`:80 Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/7.0.10-24-g37d982e\ \(Linux\;\ x86_64\ Ubuntu\ 24.04.5\ LTS\)\ curl/8.5.0 --header Accept-Language:\ en --fail --progress-bar --
  - annotation failure `.github`:53 Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/7.0.10-24-g37d982e\ \(Linux\;\ x86_64\ Ubuntu\ 24.04.5\ LTS\)\ curl/8.5.0 --header Accept-Language:\ en --fail --progress-bar --
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 7. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
##[error]Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/7.0.10-24-g37d982e\ \(Linux\;\ x86_64\ Ubuntu\ 24.04.5\ LTS\)\ curl/8.5.0 --header Accept-Language:\ en --fail --progress-bar --silent --remote-time --output /home/runner/.cache/Homebrew/api/formula.jws.json.new --locat
curl: (28) Operation too slow. Less than 100 bytes/sec transferred the last 5 seconds
000
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
##[error]Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/7.0.10-24-g37d982e\ \(Linux\;\ x86_64\ Ubuntu\ 24.04.5\ LTS\)\ curl/8.5.0 --header Accept-Language:\ en --fail --progress-bar --silent --remote-time --output /home/runner/.cache/Homebrew/api/formula.jws.json.new --locat
curl: (28) Operation too slow. Less than 100 bytes/sec transferred the last 5 seconds
000
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/eb02c69dbabdb66ff183c614f4ce7ab3c077592c/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-20T10:37:37Z head `bc5bf656d3`; merged 2026-10-20T10:53:42Z; removed 2026-10-20T10:53:42Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 6, 8 files
artefact matches in base files: none
#### Candidate partners (6: landed in (t_ci, group creation] + in flight ahead)
- #24303 [in_flight]   — 3 files, no match
- #24302 [in_flight]   — 3 files, no match
- #24304 [in_flight]   — 2 files, no match
- #24304 [landed] 2026-10-20T07:49:19Z Merge pull request #24304 from IngmarStein/tar-utf8-locale — 2 files, no match
- #24302 [landed] 2026-10-20T07:55:16Z Merge pull request #24302 from Homebrew/api-dependency-tag-union — 3 files, no match
- #24303 [landed] 2026-10-20T07:55:55Z Merge pull request #24303 from Homebrew/tap-trust-newline — 3 files, no match

### 335. `Homebrew/brew#24316@2026-10-22T08:14:17Z`
- PR: https://github.com/Homebrew/brew/pull/24316 · removed 2026-10-22T08:14:17Z by github-merge-queue · admitted 2026-10-22T07:48:01Z · group head `98e4a0582bce` · base `3c6a221562dc`
- PR files (9): `Library/Homebrew/dev-cmd/create.rb`, `Library/Homebrew/dev-cmd/generate-zap.rb`, `Library/Homebrew/test/dev-cmd/create_spec.rb`, `Library/Homebrew/test/dev-cmd/generate-zap_spec.rb`, `completions/fish/brew.fish`, `completions/zsh/_brew`, `docs/Cask-Cookbook.md`, `docs/Manpage.md`, `manpages/brew.1`
- head at attempt `d2f178865ab9` (merge-group commit parent); t_ci 2026-10-21T12:44:47Z; head at next event `1fd644f5ed98`; next event {'at': '2026-10-22T08:31:33Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-22T08:31:33Z head `1fd644f5ed` → merged
- final: MERGED head `1fd644f5ed98` merged 2026-10-22T08:47:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/eb02c69dbabdb66ff183c614f4ce7ab3c077592c/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `opt/homebrew/Library/Homebrew/test/coverage/coverage.xml`, `opt/homebrew/Library/Homebrew/test/download_queue_spec.rb`, `test/cask/lifecycle_temp_spec.rb`, `test/cmd/shellenv_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/39743056253/job/119704756084
  - annotation failure `.github`:189 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/download_queue_spec.rb`:199 Homebrew::DownloadQueue reports every fatal checksum mismatch when downloads share a cached file

Failure/Error: expect(download_queue.failed_downloads).to contain_exactly(downloadable, shared_downloadable)

  expected collection contained:  [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDo
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:115 brew shellenv prepends default man directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in fish

Skipped: fish is not installed
```text
bqlog: Cross-language logging library
buildkite: Work with Buildkite from the command-line
dnswire: Library for encoding/decoding different DNS encapsulations
openssl@3.6: Cryptography and SSL/TLS Toolkit
pdfcraft-cli: Headless PdfCraft CLI and MCP server to create, edit, inspect and fill PDFs
...
##[endgroup]
Cache hit for: macos-26-tests-rubygems-7c4add09d480c91c18a6babc6e5c5429957daf79bc4ae267870b5bcd479da0ae
Received 44666200 of 44666200 (100.0%), 53.9 MBs/sec
Cache Size: ~43 MB (44666200 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/cc6891c6-cfc2-4c2a-b1aa-0ea784a91bd4/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Skipped: fish is not installed
.............................F
##[error]Homebrew::DownloadQueue reports every fatal checksum mismatch when downloads share a cached file

Failure/Error: expect(download_queue.failed_downloads).to contain_exactly(downloadable, shared_downloadable)

  expected collection contained:  [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>]
  actual collection contained:    [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>]
  the extra elements were:        [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>]
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv exports Homebrew's directories in fish
...
     # ./test/cmd/shellenv_spec.rb:110

Failures:

  1) Homebrew::DownloadQueue reports every fatal checksum mismatch when downloads share a cached file
     Failure/Error: expect(download_queue.failed_downloads).to contain_exactly(downloadable, shared_downloadable)

       expected collection contained:  [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>]
       actual collection contained:    [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>]
       the extra elements were:        [#<InstanceDouble(Downloadable) (anonymous)>, #<InstanceDouble(Downloadable) (anonymous)>]
...

Top 3 slowest examples (27.13 seconds, 4.8% of total time):
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    10.79 seconds ./test/cask/lifecycle_temp_spec.rb:119
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    8.2 seconds ./test/cask/lifecycle_temp_spec.rb:119
  Tab::create omits the default bottle build prefix
...
Branch coverage: 13436 / 31396 (42.79%)
Coverage report generated for brew:, brew:2, brew:3, brew_i:3527:, brew_i:3528:2, brew_i:3529:3 to /opt/homebrew/Library/Homebrew/test/coverage/coverage.xml.
Tests Failed
Line Coverage: 69.15% (52842 / 76413)
Branch Coverage: 42.8% (13436 / 31396)
...

Took 595 seconds (9:55)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/eb02c69dbabdb66ff183c614f4ce7ab3c077592c/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=failure, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-10-22T08:14:20Z commit `1fd644f5ed` parents=1 Prefill `app` and `zap` in `brew create --cask` — files: `Library/Homebrew/dev-cmd/create.rb`, `Library/Homebrew/dev-cmd/generate-zap.rb`, `Library/Homebrew/test/dev-cmd/create_spec.rb`, `Library/Homebrew/test/dev-cmd/generate-zap_spec.rb`, `completions/fish/brew.fish`, `completions/zsh/_brew`, `docs/Cask-Cookbook.md`, `docs/Manpage.md`, `manpages/brew.1`
- 2026-10-22T08:14:22Z force_push `1fd644f5ed` parents=1 Prefill `app` and `zap` in `brew create --cask` — files: `Library/Homebrew/dev-cmd/create.rb`, `Library/Homebrew/dev-cmd/generate-zap.rb`, `Library/Homebrew/test/dev-cmd/create_spec.rb`, `Library/Homebrew/test/dev-cmd/generate-zap_spec.rb`, `completions/fish/brew.fish`, `completions/zsh/_brew`, `docs/Cask-Cookbook.md`, `docs/Manpage.md`, `manpages/brew.1`
#### Later queue events
added 2026-10-22T08:31:33Z head `1fd644f5ed`; removed 2026-10-22T08:47:34Z merged; merged 2026-10-22T08:47:35Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 12, 22 files
artefact matches in base files: none
#### Candidate partners (6: landed in (t_ci, group creation] + in flight ahead)
- #24315 [in_flight]   — **matches: `Library/Homebrew/dev-cmd/generate-zap.rb`, `Library/Homebrew/test/dev-cmd/generate-zap_spec.rb`, `docs/Cask-Cookbook.md`, `docs/Manpage.md`, `manpages/brew.1`**
- #24315 [landed] 2026-10-22T07:48:00Z Merge pull request #24315 from Homebrew/zap_audit — **matches: `Library/Homebrew/dev-cmd/generate-zap.rb`, `Library/Homebrew/test/dev-cmd/generate-zap_spec.rb`, `docs/Cask-Cookbook.md`, `docs/Manpage.md`, `manpages/brew.1`**
- #24289 [in_flight]   — 21 files, no match
- #24318 [in_flight]   — 1 files, no match
- #24318 [landed] 2026-10-22T07:36:26Z Merge pull request #24318 from hyuraku/info-drop-stale-todo — 1 files, no match
- #24289 [landed] 2026-10-22T07:47:32Z Merge pull request #24289 from edel67/bundle-cleanup-failure-reporting — 21 files, no match

### 336. `Homebrew/brew#24383@2026-10-29T14:56:04Z`
- PR: https://github.com/Homebrew/brew/pull/24383 · removed 2026-10-29T14:56:04Z by github-merge-queue · admitted 2026-10-29T14:37:54Z · group head `db3886a4c004` · base `3ef701b4e99c`
- PR files (5): `Library/Homebrew/diagnostic.rb`, `Library/Homebrew/extend/os/mac/diagnostic.rb`, `Library/Homebrew/sorbet/rbi/shims/openssl.rbi`, `Library/Homebrew/test/diagnostic/emudhra_certificates_spec.rb`, `Library/Homebrew/utils/emudhra_certificates.rb`
- head at attempt `c2b4005f8ad1` (merge-group commit parent); t_ci 2026-10-29T13:40:51Z; head at next event `c2b4005f8ad1`; next event {'at': '2026-10-29T14:58:14Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-29T14:58:14Z head `c2b4005f8a` → merged
- final: MERGED head `c2b4005f8ad1` merged 2026-10-29T15:17:39Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 26 files
#### Failing jobs
- **Docker / docker (x86_64 Ubuntu 26.04)** [failure, attempt 1] failed steps ['Build Docker image'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/40893462199/job/123516312691
  - annotation failure `.github`:310 buildx failed with: failed to build: failed to solve: process "/bin/sh -c git clone https://github.com/homebrew/homebrew-core /tmp/homebrew-core || git -C /tmp/homebrew-core fetch origin main   && git -C /tmp/homebrew-core checkout --force -B main \"${HOMEBREW_CORE_REVISION:-origin/main}\"   && mkdi
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
#13 [stage-0 5/7] RUN --mount=type=cache,target=/tmp/homebrew-core,uid="1000",sharing=locked   git clone https://github.com/homebrew/homebrew-core /tmp/homebrew-core || git -C /tmp/homebrew-core fetch origin main   && git -C /tmp/homebrew-core checkout --force -B main "8701235251a995187352bd621a2f182a1127fa8c"   && mkdir -p /home/linuxbrew/.linuxbrew/Homebrew/Library/Taps/homebrew/homebrew-core   
#13 0.063 Cloning into '/tmp/homebrew-core'...
#13 125.1 error: RPC failed; curl 92 HTTP/2 stream 5 was not closed cleanly: CANCEL (err 8)
#13 125.1 error: 10598 bytes of body are still expected
#13 125.1 fetch-pack: unexpected disconnect while reading sideband packet
#13 125.1 fatal: early EOF
#13 125.1 fatal: fetch-pack: invalid index-pack output
#13 125.2 fatal: not a git repository (or any parent up to mount point /tmp)
#13 125.2 Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
#13 ERROR: process "/bin/sh -c git clone https://github.com/homebrew/homebrew-core /tmp/homebrew-core || git -C /tmp/homebrew-core fetch origin main   && git -C /tmp/homebrew-core checkout --force -B main \"${HOMEBREW_CORE_REVISION:-origin/main}\"   && mkdir -p /home/linuxbrew/.linuxbrew/Homebrew/Library/Taps/homebrew/homebrew-core   && cp -r /tmp/homebrew-core /home/linuxbrew/.linuxbrew/Homebrew/
------
 > [stage-0 5/7] RUN --mount=type=cache,target=/tmp/homebrew-core,uid="1000",sharing=locked   git clone https://github.com/homebrew/homebrew-core /tmp/homebrew-core || git -C /tmp/homebrew-core fetch origin main   && git -C /tmp/homebrew-core checkout --force -B main "8701235251a995187352bd621a2f182a1127fa8c"   && mkdir -p /home/linuxbrew/.linuxbrew/Homebrew/Library/Taps/homebrew/homebrew-core   &
0.063 Cloning into '/tmp/homebrew-core'...
125.1 error: RPC failed; curl 92 HTTP/2 stream 5 was not closed cleanly: CANCEL (err 8)
125.1 error: 10598 bytes of body are still expected
125.1 fetch-pack: unexpected disconnect while reading sideband packet
125.1 fatal: early EOF
125.1 fatal: fetch-pack: invalid index-pack output
...
  85 |     
--------------------
ERROR: failed to build: failed to solve: process "/bin/sh -c git clone https://github.com/homebrew/homebrew-core /tmp/homebrew-core || git -C /tmp/homebrew-core fetch origin main   && git -C /tmp/homebrew-core checkout --force -B main \"${HOMEBREW_CORE_REVISION:-origin/main}\"   && mkdir -p /home/linuxbrew/.linuxbrew/Homebrew/Library/Taps/homebrew/homebrew-core   && cp -r /tmp/homebrew-core /home/
##[group]Reference
builder-29536d70-7f90-4d79-ae17-e770a13040fd/builder-29536d70-7f90-4d79-ae17-e770a13040fd0/vcvwcyz4dyfbfsgahtz07sv18
...
Build summary supported!
##[endgroup]
##[error]buildx failed with: failed to build: failed to solve: process "/bin/sh -c git clone https://github.com/homebrew/homebrew-core /tmp/homebrew-core || git -C /tmp/homebrew-core fetch origin main   && git -C /tmp/homebrew-core checkout --force -B main \"${HOMEBREW_CORE_REVISION:-origin/main}\"   && mkdir -p /home/linuxbrew/.linuxbrew/Homebrew/Library/Taps/homebrew/homebrew-core   && cp -r /tm
Post job cleanup.
##[group]Generating build summary
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, determine-runners=success, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, macOS 15-arm64=success, macOS 26-arm64=success, macOS 27-arm64=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-29T14:58:14Z head `c2b4005f8a`; merged 2026-10-29T15:17:39Z; removed 2026-10-29T15:17:39Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 337. `Homebrew/brew#24418@2026-11-01T12:55:54Z`
- PR: https://github.com/Homebrew/brew/pull/24418 · removed 2026-11-01T12:55:54Z by github-merge-queue · admitted 2026-11-01T12:49:28Z · group head `cede68b8cb9f` · base `1f55ebf83530`
- PR files (4): `Library/Homebrew/cask/artifact/app.rb`, `Library/Homebrew/keg.rb`, `Library/Homebrew/tap.rb`, `Library/Homebrew/utils.rb`
- head at attempt `585447432d88` (merge-group commit parent); t_ci 2026-10-31T23:32:03Z; head at next event `585447432d88`; next event {'at': '2026-11-01T13:19:27Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-01T13:19:27Z head `585447432d` → failed_checks; 2026-11-01T13:48:28Z head `585447432d` → failed_checks; 2026-11-01T14:22:40Z head `585447432d` → merged
- final: MERGED head `585447432d88` merged 2026-11-01T14:41:21Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/coverage/coverage.xml`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/diagnostic/git_config_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/formula_installer_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/sandbox_shared_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/sandbox_shared_spec.rb`
- base delta to merge commit: 6 files
#### Failing jobs
- **CI / tests (generic OS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41308332353/job/124853270732
  - annotation failure `.github`:533 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/sandbox_shared_spec.rb`:739 Sandbox#allow_process_exec allows a process to run outside the sandbox when requested

Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

  expected #<Sandbox::SandboxPathFilter:0x0000714d8bbfef38 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have att
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:115 brew shellenv prepends default man directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:115 brew shellenv prepends default man directories in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in zsh

Skipped: zsh is not installed
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 8388608 of 40786264 (20.6%), 8.0 MBs/sec
Received 40786264 of 40786264 (100.0%), 29.5 MBs/sec
Cache Size: ~39 MB (40786264 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/8e0a1d51-ac40-4a5c-9c9a-ff4e7611f703/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) FormulaInstaller offline installation
...

Top 3 slowest examples (16.66 seconds, 3.5% of total time):
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    6.92 seconds ./test/cmd/upgrade_spec.rb:181
  SystemCommand when the timeout expires kills the whole process group, including descendants ignoring TERM
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv prepends default man directories in zsh
...
Randomized with seed 27668
................................................................................................................................................................................................................................................................................................................................................................................................................
Tests Failed
##[error]Sandbox#allow_process_exec allows a process to run outside the sandbox when requested

Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

  expected #<Sandbox::SandboxPathFilter:0x0000714d8bbfef38 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have attributes {path: "/usr/bin/sudo", type: :literal} but had attributes {path: "/usr/lib/cargo/bin/sudo", type: :literal}
  Diff:
  @@ -1,2 +1,2 @@
...
..........................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Sandbox#capture confinement allows reading only its private temporary directory under a denied parent
...
     # ./test/sandbox_shared_spec.rb:292

Failures:

  1) Sandbox#allow_process_exec allows a process to run outside the sandbox when requested
     Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

       expected #<Sandbox::SandboxPathFilter:0x0000714d8bbfef38 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have attributes {path: "/usr/bin/sudo", type: :literal} but had attributes {path: "/usr/lib/cargo/bin/sudo", type: :literal}
       Diff:
       @@ -1,2 +1,2 @@
...

Took 526 seconds (8:46)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
- **CI / tests (generic OS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41308332353/job/124853270758
  - annotation failure `.github`:269 Process completed with exit code 1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:273 PyPI.pip_report passes proxy settings into the sandbox

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:293 PyPI.pip_report warns when the available sandbox cannot isolate metadata changes

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:264 PyPI.pip_report captures metadata with a minimal sandbox environment

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/diagnostic/git_config_spec.rb`:42 Homebrew::Diagnostic::Checks#check_git_config_in_sandbox reads valid configuration in the native download sandbox

Skipped: Sandboxing is unavailable.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:24 shims/shared/curl loads only the explicit config when adding certificate options

Failure/Error:
  SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                     args: [disable, "--config", (config_dir/"custom.curlrc").to_s,
                            "--silent", "file://#{File::NULL}"]
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:32 shims/shared/curl loads the default config when not disabled

Failure/Error:
  expect(SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                            args: ["--silent", "file://#{File::NULL}"]).stdout)
    .to eq("default-config-readdefault-config-read")

ErrorDuringExecution:
  Fa
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:17 shims/shared/curl disables the default config when adding certificate options

Failure/Error:
  SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                     args: [disable, "--silent", "file://#{File::NULL}"]).stdout

ErrorDuringExecution:
  Failure while executing; `/usr/bin/env /home
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 40786264 of 40786264 (100.0%), 142.5 MBs/sec
Cache Size: ~39 MB (40786264 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/1385afa8-dbf2-4c68-a3b8-7c768fc1b075/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 39691
.........................................................................................................................................................................................................................F
##[error]shims/shared/curl disables the default config when adding certificate options

Failure/Error:
...
  curl: try 'curl --help' or 'curl --manual' for more information
F
##[error]shims/shared/curl loads the default config when not disabled

Failure/Error:
...
  curl: try 'curl --help' or 'curl --manual' for more information
F
##[error]shims/shared/curl loads only the explicit config when adding certificate options

Failure/Error:
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) shims/shared/curl disables the default config when adding certificate options
...
.....................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Homebrew::Diagnostic::Checks#check_git_config_in_sandbox reads valid configuration in the native download sandbox
...
Coverage report generated for brew:, brew:2, brew:3, brew:4, brew_i:2752:, brew_i:2753:2, brew_i:2754:3, brew_i:2755:4 to /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/coverage/coverage.xml.
Line Coverage: 63.78% (49380 / 77425)
Tests Failed
Branch Coverage: 36.74% (11740 / 31950)

...

Took 331 seconds (5:31)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24412: CI | tests (generic OS, 1/2) | Run brew tests, #24416: CI | tests (generic OS, 1/2) | Run brew tests
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-01T13:19:27Z head `585447432d`; removed 2026-11-01T13:24:57Z failed_checks; added 2026-11-01T13:48:28Z head `585447432d`; removed 2026-11-01T13:54:39Z failed_checks; added 2026-11-01T14:22:40Z head `585447432d`; merged 2026-11-01T14:41:21Z; removed 2026-11-01T14:41:21Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 338. `Homebrew/brew#24418@2026-11-01T13:24:57Z`
- PR: https://github.com/Homebrew/brew/pull/24418 · removed 2026-11-01T13:24:57Z by github-merge-queue · admitted 2026-11-01T13:19:27Z · group head `a2164c0b1613` · base `1f55ebf83530`
- PR files (4): `Library/Homebrew/cask/artifact/app.rb`, `Library/Homebrew/keg.rb`, `Library/Homebrew/tap.rb`, `Library/Homebrew/utils.rb`
- head at attempt `585447432d88` (merge-group commit parent); t_ci 2026-10-31T23:32:03Z; head at next event `585447432d88`; next event {'at': '2026-11-01T13:48:28Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-01T13:48:28Z head `585447432d` → failed_checks; 2026-11-01T14:22:40Z head `585447432d` → merged
- final: MERGED head `585447432d88` merged 2026-11-01T14:41:21Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/diagnostic/git_config_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/formula_installer_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/sandbox_shared_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`, `test/bundle/installer_spec.rb`, `test/cmd/install_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/dev-cmd/test_spec.rb`, `test/sandbox_shared_spec.rb`
- base delta to merge commit: 6 files
#### Failing jobs
- **CI / tests (generic OS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41310725306/job/124860337829
  - annotation failure `.github`:269 Process completed with exit code 1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:264 PyPI.pip_report captures metadata with a minimal sandbox environment

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:273 PyPI.pip_report passes proxy settings into the sandbox

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:293 PyPI.pip_report warns when the available sandbox cannot isolate metadata changes

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/diagnostic/git_config_spec.rb`:42 Homebrew::Diagnostic::Checks#check_git_config_in_sandbox reads valid configuration in the native download sandbox

Skipped: Sandboxing is unavailable.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:17 shims/shared/curl disables the default config when adding certificate options

Failure/Error:
  SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                     args: [disable, "--silent", "file://#{File::NULL}"]).stdout

ErrorDuringExecution:
  Failure while executing; `/usr/bin/env /home
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:32 shims/shared/curl loads the default config when not disabled

Failure/Error:
  expect(SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                            args: ["--silent", "file://#{File::NULL}"]).stdout)
    .to eq("default-config-readdefault-config-read")

ErrorDuringExecution:
  Fa
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:24 shims/shared/curl loads only the explicit config when adding certificate options

Failure/Error:
  SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                     args: [disable, "--config", (config_dir/"custom.curlrc").to_s,
                            "--silent", "file://#{File::NULL}"]
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 40786264 of 40786264 (100.0%), 47.0 MBs/sec
Cache Size: ~39 MB (40786264 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/d5f45022-d69c-48df-b30a-d3cb417084ae/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 50007
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]shims/shared/curl loads only the explicit config when adding certificate options

Failure/Error:
...
  curl: try 'curl --help' or 'curl --manual' for more information
F
##[error]shims/shared/curl loads the default config when not disabled

Failure/Error:
...
  curl: try 'curl --help' or 'curl --manual' for more information
F
##[error]shims/shared/curl disables the default config when adding certificate options

Failure/Error:
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) shims/shared/curl loads only the explicit config when adding certificate options
...
.............................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Homebrew::Diagnostic::Checks#check_git_config_in_sandbox reads valid configuration in the native download sandbox
...
Randomized with seed 50007
................................................................................................................................................................................................................................................................................................................................................................................................................
Tests Failed

Top 3 slowest examples (8.79 seconds, 3.5% of total time):
  Homebrew::DevCmd::Test tests a given Formula without process-listing warnings
    3.32 seconds ./test/dev-cmd/test_spec.rb:112
  Homebrew::Bundle::Installer native extension batches retries only entries left uninstalled by a failed native batch
    2.83 seconds ./test/bundle/installer_spec.rb:511
  Homebrew::Style.check_style_json returns offenses when RuboCop reports offenses
...

Took 258 seconds (4:18)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
- **CI / tests (generic OS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41310725306/job/124860337862
  - annotation failure `.github`:533 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/sandbox_shared_spec.rb`:739 Sandbox#allow_process_exec allows a process to run outside the sandbox when requested

Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

  expected #<Sandbox::SandboxPathFilter:0x00007147105b83a8 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have att
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in zsh

Skipped: zsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for zsh

Skipped: zsh is not installed
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 40786264 of 40786264 (100.0%), 44.3 MBs/sec
Cache Size: ~39 MB (40786264 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/46b492e3-34c5-4e7d-917c-d185f1adc3c0/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) FormulaInstaller offline installation
...
  Homebrew::Cmd::InstallCmd when installing HEAD installs a HEAD Formula
    6.92 seconds ./test/cmd/install_spec.rb:642
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    6.42 seconds ./test/cmd/upgrade_spec.rb:181
  SystemCommand when the timeout expires kills the whole process group, including descendants ignoring TERM
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv prioritises Homebrew Info directories already present in INFOPATH in zsh
...
Skipped: Sandbox unavailable.
.............................................................F
Tests Failed
##[error]Sandbox#allow_process_exec allows a process to run outside the sandbox when requested

Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

  expected #<Sandbox::SandboxPathFilter:0x00007147105b83a8 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have attributes {path: "/usr/bin/sudo", type: :literal} but had attributes {path: "/usr/lib/cargo/bin/sudo", type: :literal}
  Diff:
  @@ -1,2 +1,2 @@
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Sandbox#capture confinement allows its output directory and denies writes through an escaping symlink
...
     # ./test/sandbox_shared_spec.rb:272

Failures:

  1) Sandbox#allow_process_exec allows a process to run outside the sandbox when requested
     Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

       expected #<Sandbox::SandboxPathFilter:0x00007147105b83a8 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have attributes {path: "/usr/bin/sudo", type: :literal} but had attributes {path: "/usr/lib/cargo/bin/sudo", type: :literal}
       Diff:
       @@ -1,2 +1,2 @@
...

Took 422 seconds (7:02)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24412: CI | tests (generic OS, 1/2) | Run brew tests, #24416: CI | tests (generic OS, 1/2) | Run brew tests
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-01T13:48:28Z head `585447432d`; removed 2026-11-01T13:54:39Z failed_checks; added 2026-11-01T14:22:40Z head `585447432d`; merged 2026-11-01T14:41:21Z; removed 2026-11-01T14:41:21Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 339. `Homebrew/brew#24418@2026-11-01T13:54:39Z`
- PR: https://github.com/Homebrew/brew/pull/24418 · removed 2026-11-01T13:54:39Z by github-merge-queue · admitted 2026-11-01T13:48:28Z · group head `eb6535ffe89a` · base `1f55ebf83530`
- PR files (4): `Library/Homebrew/cask/artifact/app.rb`, `Library/Homebrew/keg.rb`, `Library/Homebrew/tap.rb`, `Library/Homebrew/utils.rb`
- head at attempt `585447432d88` (merge-group commit parent); t_ci 2026-10-31T23:32:03Z; head at next event `585447432d88`; next event {'at': '2026-11-01T14:22:40Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-01T14:22:40Z head `585447432d` → merged
- final: MERGED head `585447432d88` merged 2026-11-01T14:41:21Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/coverage/coverage.xml`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/diagnostic/git_config_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/formula_installer_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/sandbox_shared_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`, `test/cmd/upgrade_spec.rb`, `test/sandbox_shared_spec.rb`
- base delta to merge commit: 6 files
#### Failing jobs
- **CI / tests (generic OS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41313066226/job/124867315467
  - annotation failure `.github`:269 Process completed with exit code 1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:293 PyPI.pip_report warns when the available sandbox cannot isolate metadata changes

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:273 PyPI.pip_report passes proxy settings into the sandbox

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`:264 PyPI.pip_report captures metadata with a minimal sandbox environment

Skipped: The sandbox is not available.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/diagnostic/git_config_spec.rb`:42 Homebrew::Diagnostic::Checks#check_git_config_in_sandbox reads valid configuration in the native download sandbox

Skipped: Sandboxing is unavailable.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:32 shims/shared/curl loads the default config when not disabled

Failure/Error:
  expect(SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                            args: ["--silent", "file://#{File::NULL}"]).stdout)
    .to eq("default-config-readdefault-config-read")

ErrorDuringExecution:
  Fa
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:24 shims/shared/curl loads only the explicit config when adding certificate options

Failure/Error:
  SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                     args: [disable, "--config", (config_dir/"custom.curlrc").to_s,
                            "--silent", "file://#{File::NULL}"]
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/shims/shared/curl_spec.rb`:17 shims/shared/curl disables the default config when adding certificate options

Failure/Error:
  SystemCommand.run!(HOMEBREW_SHIMS_PATH/"shared/curl",
                     args: [disable, "--silent", "file://#{File::NULL}"]).stdout

ErrorDuringExecution:
  Failure while executing; `/usr/bin/env /home
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 40786264 of 40786264 (100.0%), 44.6 MBs/sec
Cache Size: ~39 MB (40786264 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/7b17ba23-3580-46e6-96ea-01d28465a952/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Randomized with seed 27482
.....................................................................................................................................F
##[error]shims/shared/curl disables the default config when adding certificate options

Failure/Error:
...
  curl: try 'curl --help' or 'curl --manual' for more information
F
##[error]shims/shared/curl loads only the explicit config when adding certificate options

Failure/Error:
...
  curl: try 'curl --help' or 'curl --manual' for more information
F
##[error]shims/shared/curl loads the default config when not disabled

Failure/Error:
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) shims/shared/curl disables the default config when adding certificate options
...
.................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Homebrew::Diagnostic::Checks#check_git_config_in_sandbox reads valid configuration in the native download sandbox
...
Coverage report generated for brew:, brew:2, brew:3, brew:4, brew_i:2753:2, brew_i:2754:3, brew_i:2755:, brew_i:2756:4 to /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/coverage/coverage.xml.
Line Coverage: 63.77% (49377 / 77425)
Tests Failed
Branch Coverage: 36.74% (11742 / 31958)

...

Took 319 seconds (5:19)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
- **CI / tests (generic OS, 1/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41313066226/job/124867315489
  - annotation failure `.github`:533 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/sandbox_shared_spec.rb`:739 Sandbox#allow_process_exec allows a process to run outside the sandbox when requested

Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

  expected #<Sandbox::SandboxPathFilter:0x00007512dd4b2890 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have att
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:96 brew shellenv ignores customised path_helper configuration in csh

Skipped: csh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in tcsh

Skipped: tcsh is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in fish

Skipped: fish is not installed
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in tcsh

Skipped: tcsh is not installed
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 40786264 of 40786264 (100.0%), 124.7 MBs/sec
Cache Size: ~39 MB (40786264 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/f72d3596-07de-4024-8375-cc15628dbf05/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
.....................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) FormulaInstaller offline installation
...

Top 3 slowest examples (19.49 seconds, 4.1% of total time):
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    7.11 seconds ./test/cmd/upgrade_spec.rb:181
  Homebrew::Cmd::InstallCmd when installing HEAD installs a HEAD Formula
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv preserves Info directories in zsh
...
Skipped: Sandbox unavailable.
............................................F
##[error]Sandbox#allow_process_exec allows a process to run outside the sandbox when requested

Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

  expected #<Sandbox::SandboxPathFilter:0x00007512dd4b2890 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have attributes {path: "/usr/bin/sudo", type: :literal} but had attributes {path: "/usr/lib/cargo/bin/sudo", type: :literal}
  Diff:
  @@ -1,2 +1,2 @@
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Sandbox#capture confinement allows reading only its private temporary directory under a denied parent
...
     # ./test/sandbox_shared_spec.rb:292

Failures:

Tests Failed
  1) Sandbox#allow_process_exec allows a process to run outside the sandbox when requested
     Failure/Error: expect(rule.filter).to have_attributes(path: "/usr/bin/sudo", type: :literal)

       expected #<Sandbox::SandboxPathFilter:0x00007512dd4b2890 @path="/usr/lib/cargo/bin/sudo", @type=:literal> to have attributes {path: "/usr/bin/sudo", type: :literal} but had attributes {path: "/usr/lib/cargo/bin/sudo", type: :literal}
       Diff:
       @@ -1,2 +1,2 @@
...

Took 538 seconds (8:58)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24412: CI | tests (generic OS, 1/2) | Run brew tests, #24416: CI | tests (generic OS, 1/2) | Run brew tests
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-01T14:22:40Z head `585447432d`; merged 2026-11-01T14:41:21Z; removed 2026-11-01T14:41:21Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 340. `Homebrew/brew#24463@2026-11-03T21:16:44Z`
- PR: https://github.com/Homebrew/brew/pull/24463 · removed 2026-11-03T21:16:44Z by github-merge-queue · admitted 2026-11-03T20:44:54Z · group head `8bfd03e993f9` · base `7a9af24212cb`
- PR files (4): `Library/Homebrew/dev-cmd/bump-formula-pr.rb`, `Library/Homebrew/formula.rb`, `Library/Homebrew/test/utils/pypi_spec.rb`, `Library/Homebrew/utils/pypi.rb`
- head at attempt `f5b38189e378` (merge-group commit parent); t_ci 2026-11-03T17:04:01Z; head at next event `b0491cad08db`; next event {'at': '2026-11-03T21:22:16Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-03T21:22:16Z head `f5b38189e3` → failed_checks; 2026-11-03T22:27:59Z head `ee38ce4dc0` → merged
- final: MERGED head `ee38ce4dc01d` merged 2026-11-03T22:45:49Z
- facts: runs found True; bad run conclusions ['cancelled']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 1/2)** [cancelled, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41715450725/job/126194121360
  - annotation failure `.github`:1 The job has exceeded the maximum execution time of 30m0s
  - annotation failure `.github`:131 The operation was canceled.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:115 brew shellenv prepends default man directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 0 of 44824916 (0.0%), 0.0 MBs/sec
Received 44824916 of 44824916 (100.0%), 22.3 MBs/sec
Cache Size: ~43 MB (44824916 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/ac5853e7-e419-4146-85d4-80e787d8b6f6/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv ignores customised path_helper configuration in fish
...

Randomized with seed 64324
##[error]The operation was canceled.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-03T21:22:16Z head `b0491cad08`; removed 2026-11-03T21:56:02Z failed_checks; added 2026-11-03T22:27:59Z head `ee38ce4dc0`; removed 2026-11-03T22:45:48Z merged; merged 2026-11-03T22:45:49Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 7, 30 files
artefact matches in base files: none
#### Candidate partners (3: landed in (t_ci, group creation] + in flight ahead)
- #24461 [landed] 2026-11-03T17:49:43Z Merge pull request #24461 from Homebrew/security-team — 10 files, no match
- #24464 [landed] 2026-11-03T18:03:12Z Merge pull request #24464 from Homebrew/curl-header-input — 14 files, no match
- #24462 [landed] 2026-11-03T18:39:24Z Merge pull request #24462 from Homebrew/info-removed-from-tap — 7 files, no match

### 341. `Homebrew/brew#24463@2026-11-03T21:56:02Z`
- PR: https://github.com/Homebrew/brew/pull/24463 · removed 2026-11-03T21:56:02Z by github-merge-queue · admitted 2026-11-03T21:22:16Z · group head `2aa960d6b866` · base `7a9af24212cb`
- PR files (4): `Library/Homebrew/dev-cmd/bump-formula-pr.rb`, `Library/Homebrew/formula.rb`, `Library/Homebrew/test/utils/pypi_spec.rb`, `Library/Homebrew/utils/pypi.rb`
- head at attempt `f5b38189e378` (merge-group commit parent); t_ci 2026-11-03T17:04:01Z; head at next event `ee38ce4dc01d`; next event {'at': '2026-11-03T22:27:59Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-03T22:27:59Z head `ee38ce4dc0` → merged
- final: MERGED head `ee38ce4dc01d` merged 2026-11-03T22:45:49Z
- facts: runs found True; bad run conclusions ['cancelled']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`, `test/cask/lifecycle_temp_spec.rb`, `test/dev-cmd/unpack_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 1/2)** [cancelled, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41721230139/job/126215496778
  - annotation failure `.github`:1 The job has exceeded the maximum execution time of 30m0s
  - annotation failure `.github`:131 The operation was canceled.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:115 brew shellenv prepends default man directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:110 brew shellenv preserves existing FPATH entries and adds completions for fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:152 brew shellenv prioritises Homebrew Info directories already present in INFOPATH in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:138 brew shellenv preserves Info directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:80 brew shellenv exports Homebrew's directories in fish

Skipped: fish is not installed
  - annotation warning `/opt/homebrew/Library/Homebrew/test/cmd/shellenv_spec.rb`:88 brew shellenv prioritises Homebrew executables and preserves existing PATH entries in fish

Skipped: fish is not installed
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-35adc26c6d8452e8b7b08ff5d6764306faf3db80a5abbdfc8a9bd93aa854506a
Received 25165824 of 44824916 (56.1%), 23.6 MBs/sec
Received 44824916 of 44824916 (100.0%), 31.6 MBs/sec
Cache Size: ~43 MB (44824916 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/a586b17f-2a27-4223-a8be-92d3a939a0ab/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) brew shellenv ignores customised path_helper configuration in fish
...
  Homebrew::DevCmd::Unpack unpacks a given Formula and Cask archive
    31.71 seconds ./test/dev-cmd/unpack_spec.rb:10
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    30.57 seconds ./test/cask/lifecycle_temp_spec.rb:119

...

Randomized with seed 38827
##[error]The operation was canceled.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-11-03T22:08:44Z commit `b24b141859` parents=1 Allow updating PyPI resources when bumping non-PyPI formula — files: `Library/Homebrew/dev-cmd/bump-formula-pr.rb`, `Library/Homebrew/formula.rb`, `Library/Homebrew/test/utils/pypi_spec.rb`, `Library/Homebrew/utils/pypi.rb`
- 2026-11-03T22:08:44Z commit `ee38ce4dc0` parents=1 utils/pypi: avoid updating when stable version doesn't match — files: `Library/Homebrew/utils/pypi.rb`
- 2026-11-03T22:08:46Z force_push `ee38ce4dc0` parents=1 utils/pypi: avoid updating when stable version doesn't match — files: `Library/Homebrew/utils/pypi.rb`
#### Later queue events
added 2026-11-03T22:27:59Z head `ee38ce4dc0`; removed 2026-11-03T22:45:48Z merged; merged 2026-11-03T22:45:49Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 7, 30 files
artefact matches in base files: none
#### Candidate partners (3: landed in (t_ci, group creation] + in flight ahead)
- #24461 [landed] 2026-11-03T17:49:43Z Merge pull request #24461 from Homebrew/security-team — 10 files, no match
- #24464 [landed] 2026-11-03T18:03:12Z Merge pull request #24464 from Homebrew/curl-header-input — 14 files, no match
- #24462 [landed] 2026-11-03T18:39:24Z Merge pull request #24462 from Homebrew/info-removed-from-tap — 7 files, no match

### 342. `Homebrew/brew#24484@2026-11-04T19:55:36Z`
- PR: https://github.com/Homebrew/brew/pull/24484 · removed 2026-11-04T19:55:36Z by github-merge-queue · admitted 2026-11-04T19:41:57Z · group head `5d268f31bc31` · base `8b0b7e441938`
- PR files (5): `Library/Homebrew/brew.sh`, `Library/Homebrew/command_constants.rb`, `Library/Homebrew/commands.rb`, `Library/Homebrew/mcp_server.rb`, `Library/Homebrew/test/mcp_server_spec.rb`
- head at attempt `3349a08dc76d` (merge-group commit parent); t_ci 2026-11-04T17:52:03Z; head at next event `3349a08dc76d`; next event {'at': '2026-11-05T08:30:59Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-05T08:30:59Z head `3349a08dc7` → merged
- final: MERGED head `3349a08dc76d` merged 2026-11-05T08:49:52Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `Users/runner/Library/Caches/Homebrew/api/cask.jws.json`, `Users/runner/Library/Caches/Homebrew/api/cask_names.before.txt`, `Users/runner/Library/Caches/Homebrew/api/cask_names.txt`, `Users/runner/Library/Caches/Homebrew/api/formula.jws.json`, `actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh`
- base delta to merge commit: 17 files
#### Failing jobs
- **CI / update-test (macOS)** [failure, attempt 1] failed steps ['Run brew update-tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/41899494338/job/126819134554
  - annotation failure `.github`:1157 Process completed with exit code 1.
  - annotation failure `.github`:1156 Failure while executing; `brew update --verbose --debug` exited with 1.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
+ mv -f /Users/runner/Library/Caches/Homebrew/api/cask_names.txt /Users/runner/Library/Caches/Homebrew/api/cask_names.before.txt
+ [[ 28 -eq 0 ]]
+ echo 'Failed to download https://formulae.brew.sh/api/internal/packages.arm64_tahoe.jws.json!'
+ exec
+ rm -f /Users/runner/Library/Caches/Homebrew/api/formula.jws.json /Users/runner/Library/Caches/Homebrew/api/cask.jws.json
...
+ local stream=2
+ [[ -n 1 ]]
++ formatter_label 31 Error: 2
++ local colour=31
++ local string=Error:
...
++ printf '\033[%sm%s\033[0m' 31 Error:
+ printf '%s ' 'Error:'
Error: + [[ 0 -eq 0 ]]
+ cat
Failed to download https://formulae.brew.sh/api/internal/packages.arm64_tahoe.jws.json!
+ rm -f /Users/runner/work/brew/brew/update-test/.git/UPDATE_FAILED
+ export HOMEBREW_UPDATE_FAILED=1
...
+ return 1
+ exit 1
##[error]Failure while executing; `brew update --verbose --debug` exited with 1.
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/d482da0e602890d3160aade42e72c8556103bf04/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-05T08:30:59Z head `3349a08dc7`; merged 2026-11-05T08:49:52Z; removed 2026-11-05T08:49:52Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 4, 7 files
artefact matches in base files: none
#### Candidate partners (4: landed in (t_ci, group creation] + in flight ahead)
- #24481 [in_flight]   — 3 files, no match
- #24479 [in_flight]   — 4 files, no match
- #24479 [landed] 2026-11-04T19:40:46Z Merge pull request #24479 from Homebrew/language-specific-formula-guidance — 4 files, no match
- #24481 [landed] 2026-11-04T19:40:47Z Merge pull request #24481 from Homebrew/audit-goreleaser-resources — 3 files, no match

### 343. `Homebrew/brew#24521@2026-11-07T00:45:37Z`
- PR: https://github.com/Homebrew/brew/pull/24521 · removed 2026-11-07T00:45:37Z by github-merge-queue · admitted 2026-11-06T23:57:13Z · group head `b38505709086` · base `650524b3b281`
- PR files (1): `Library/Homebrew/sorbet/rbi/dsl/rubo_cop/cop/formula_audit/rust_check.rbi`
- head at attempt `0018aa761edb` (merge-group commit parent); t_ci 2026-11-06T23:36:34Z; head at next event `0018aa761edb`; next event {'at': '2026-11-07T00:50:33Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-07T00:50:33Z head `0018aa761e` → merged
- final: MERGED head `0018aa761edb` merged 2026-11-07T01:13:11Z
- facts: runs found True; bad run conclusions ['cancelled', 'failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / test-bot (Linux x86_64)** [failure, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/Homebrew/brew/actions/runs/42315214875/job/128226529950
  - annotation failure `.github`:1 The hosted runner lost communication with the server. Anything in your workflow that terminates the runner process, starves it for CPU/Memory, or blocks its network access can cause this error.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / test-bot (Linux x86_64)** [cancelled, attempt 2] failed steps ['Run brew install gnu-tar'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42315214875/job/128243801174
  - annotation failure `.github`:1 The run was canceled by @cho-m.
  - annotation failure `.github`:24 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> Fetching downloads for: gnu-tar
✔︎ Bottle Manifest acl (2.4.0)
##[error]The operation was canceled.
Post job cleanup.
##[command]/usr/bin/docker exec  ab59aaf0da813fc935fbc6bac8bf2729e2c397812e92c6a1862e2998a62eb50e sh -c "cat /etc/*release | grep ^ID"
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=skipped, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-07T00:50:33Z head `0018aa761e`; merged 2026-11-07T01:13:11Z; removed 2026-11-07T01:13:11Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 1 files
artefact matches in base files: none
#### Candidate partners (1: landed in (t_ci, group creation] + in flight ahead)
- #24450 [in_flight]   — 1 files, no match

### 344. `Homebrew/brew#24528@2026-11-08T09:21:43Z`
- PR: https://github.com/Homebrew/brew/pull/24528 · removed 2026-11-08T09:21:43Z by github-merge-queue · admitted 2026-11-08T09:16:14Z · group head `03ca2f073456` · base `3ccfa1d07143`
- PR files (13): `Library/Homebrew/bundle/brew.rb`, `Library/Homebrew/bundle/cask.rb`, `Library/Homebrew/bundle/installer.rb`, `Library/Homebrew/cask/artifact/moved.rb`, `Library/Homebrew/cask/installer.rb`, `Library/Homebrew/cask/reinstall.rb`, `Library/Homebrew/cmd/reinstall.rb`, `Library/Homebrew/test/bundle/brew_spec.rb`, `Library/Homebrew/test/bundle/cask_spec.rb`, `Library/Homebrew/test/bundle/installer_spec.rb`, `Library/Homebrew/test/cask/reinstall_spec.rb`, `Library/Homebrew/test/cmd/reinstall_spec.rb`, `completions/zsh/_brew`
- head at attempt `f99c33f7a9be` (merge-group commit parent); t_ci 2026-11-07T14:29:01Z; head at next event `f99c33f7a9be`; next event {'at': '2026-11-08T09:24:29Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T09:24:29Z head `f99c33f7a9` → failed_checks; 2026-11-08T11:39:35Z head `f99c33f7a9` → failed_checks; 2026-11-08T13:09:28Z head `f99c33f7a9` → merged
- final: MERGED head `f99c33f7a9be` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / bundle and services (macOS)** [failure, attempt 1] failed steps ['Run brew bundle and brew services integration tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42466486130/job/128687476497
  - annotation failure `.github`:285 Process completed with exit code 1.
  - annotation failure `.github`:169 rectangle: Download failed for rectangle.
  - annotation failure `.github`:114 Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
✔︎ Cask 1password-cli (2.42.0)
✘ Cask rectangle (2.0.4)
##[error]Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
✔︎ Cask firefox (159.0.1)
==> Installing dependencies for git: brotli, libnghttp2, libnghttp3, ca-certificates, openssl@4, libngtcp2, libpsl, libssh2, lz4, xz, zstd, curl, pcre2, json-c, libunistring and gettext
...
==> Pouring git--2.56.0_2.arm64_tahoe.bottle.tar.gz
🍺  /opt/homebrew/Cellar/git/2.56.0_2: 1,735 files, 66.3MB
##[error]rectangle: Download failed for rectangle.
==> Installing Cask 1password-cli
==> Linking Binary 'op' to '/opt/homebrew/bin/op'
...
The Tcl/Tk GUIs (e.g. gitk, git-gui) are now in the `git-gui` formula.
Subversion interoperability (git-svn) is now in the `git-svn` formula.
Installing rectangle has failed!
Installing visual-studio-code. It is not currently installed.
==> Fetching downloads for: visual-studio-code
...
Unlinking postgresql@15 formula.
Unlinking /opt/homebrew/Cellar/postgresql@15/15.19_1... 1601 symlinks removed.
`brew bundle` failed! 1 Brewfile dependency failed to install
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- **CI / test-bot (Linux containerless)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42466486130/job/128687476533
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- **CI / test-bot (Linux x86_64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42466486130/job/128687476544
  - annotation failure `.github`:97 Process completed with exit code 1.
  - annotation failure `.github`:81 1 problem in 1 formula detected.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  b58ca943c683fca381e4097e779ed3a34fa15042f1f6812ddbc6789830342bf4 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux arm64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42466486130/job/128687476550
  - annotation failure `.github`:97 Process completed with exit code 1.
  - annotation failure `.github`:81 1 problem in 1 formula detected.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  40f4659434f781d25e67a8238975b2b086a46cdd95c254d853bc048450195e84 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux x86_64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42466486130/job/128687476578
  - annotation failure `.github`:96 Process completed with exit code 1.
  - annotation failure `.github`:80 1 problem in 1 formula detected.
  - annotation failure `.github`:54 1 problem in 1 formula detected.
  - annotation warning `.github`:63 Your Homebrew's prefix is not /home/linuxbrew/.linuxbrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
xorg: N/A
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  bb27fe9d1d669ea18be08e32908a6da92ac0536e330c4f36b17a4a74f191781d sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux Homebrew glibc)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42466486130/job/128687476645
  - annotation failure `.github`:95 Process completed with exit code 1.
  - annotation failure `.github`:79 1 problem in 1 formula detected.
  - annotation warning `.github`:114 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation warning `.github`:39 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  9107ab575049109efb2450f21d3cdcd68073057b1ef248d527b9ba65c4e7a792 sh -c "cat /etc/*release | grep ^ID"
```
- … 2 more failing jobs: test-bot (macOS arm64), test-bot (no Sorbet)
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24534 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T09:24:29Z head `f99c33f7a9`; removed 2026-11-08T09:41:20Z failed_checks; added 2026-11-08T11:39:35Z head `f99c33f7a9`; removed 2026-11-08T11:48:21Z failed_checks; added 2026-11-08T13:09:28Z head `f99c33f7a9`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 7 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #24527 [landed] 2026-11-07T15:33:30Z Merge pull request #24527 from Homebrew/to-rack-possible-names — 4 files, no match
- #24523 [landed] 2026-11-07T16:15:45Z Merge pull request #24523 from dduugg/audit-typed-options — 3 files, no match

### 345. `Homebrew/brew#24528@2026-11-08T09:41:20Z`
- PR: https://github.com/Homebrew/brew/pull/24528 · removed 2026-11-08T09:41:20Z by github-merge-queue · admitted 2026-11-08T09:24:29Z · group head `5e797266b3dd` · base `3ccfa1d07143`
- PR files (13): `Library/Homebrew/bundle/brew.rb`, `Library/Homebrew/bundle/cask.rb`, `Library/Homebrew/bundle/installer.rb`, `Library/Homebrew/cask/artifact/moved.rb`, `Library/Homebrew/cask/installer.rb`, `Library/Homebrew/cask/reinstall.rb`, `Library/Homebrew/cmd/reinstall.rb`, `Library/Homebrew/test/bundle/brew_spec.rb`, `Library/Homebrew/test/bundle/cask_spec.rb`, `Library/Homebrew/test/bundle/installer_spec.rb`, `Library/Homebrew/test/cask/reinstall_spec.rb`, `Library/Homebrew/test/cmd/reinstall_spec.rb`, `completions/zsh/_brew`
- head at attempt `f99c33f7a9be` (merge-group commit parent); t_ci 2026-11-07T14:29:01Z; head at next event `f99c33f7a9be`; next event {'at': '2026-11-08T11:39:35Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T11:39:35Z head `f99c33f7a9` → failed_checks; 2026-11-08T13:09:28Z head `f99c33f7a9` → merged
- final: MERGED head `f99c33f7a9be` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / bundle and services (macOS)** [failure, attempt 1] failed steps ['Run brew bundle and brew services integration tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42467073923/job/128692012499
  - annotation failure `.github`:285 Process completed with exit code 1.
  - annotation failure `.github`:169 rectangle: Download failed for rectangle.
  - annotation failure `.github`:114 Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
✔︎ Cask 1password-cli (2.42.0)
✘ Cask rectangle (2.0.4)
##[error]Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
✔︎ Cask firefox (159.0.1)
==> Installing dependencies for git: brotli, libnghttp2, libnghttp3, ca-certificates, openssl@4, libngtcp2, libpsl, libssh2, lz4, xz, zstd, curl, pcre2, json-c, libunistring and gettext
...
==> Pouring git--2.56.0_2.arm64_tahoe.bottle.tar.gz
🍺  /opt/homebrew/Cellar/git/2.56.0_2: 1,735 files, 66.3MB
##[error]rectangle: Download failed for rectangle.
==> Installing Cask 1password-cli
==> Linking Binary 'op' to '/opt/homebrew/bin/op'
...
The Tcl/Tk GUIs (e.g. gitk, git-gui) are now in the `git-gui` formula.
Subversion interoperability (git-svn) is now in the `git-svn` formula.
Installing rectangle has failed!
Installing visual-studio-code. It is not currently installed.
==> Fetching downloads for: visual-studio-code
...
Unlinking postgresql@15 formula.
Unlinking /opt/homebrew/Cellar/postgresql@15/15.19_1... 1601 symlinks removed.
`brew bundle` failed! 1 Brewfile dependency failed to install
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- **CI / test-bot (Linux arm64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42467073923/job/128692012580
  - annotation failure `.github`:89 Process completed with exit code 1.
  - annotation failure `.github`:74 1 problem in 1 formula detected.
  - annotation warning `.github`:63 Your Homebrew's prefix is not /home/linuxbrew/.linuxbrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
```text
xorg: N/A
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  cef602a0214539f68dc358144932c35b710d5a5767193224bc0bad14ed2b00a2 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux x86_64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42467073923/job/128692012585
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  f6722250d0ba84f778e828f6d997d2292a8d0f1d45202a29c47e6c2a3154a2df sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux arm64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42467073923/job/128692012611
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:75 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  332c9abf3fa19f6f46cd0cbba1590d80f06a9d5961211af38db8e12bbf89dc7a sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (no Sorbet)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42467073923/job/128692012631
  - annotation failure `.github`:91 Process completed with exit code 1.
  - annotation failure `.github`:76 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  bbbe21c2c03a34310a2609e3af7c479ae2c63ccffdf9b6082f84766c7d2dc4d2 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux containerless)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42467073923/job/128692012655
  - annotation failure `.github`:97 Process completed with exit code 1.
  - annotation failure `.github`:81 1 problem in 1 formula detected.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- … 4 more failing jobs: test-bot (Linux Homebrew glibc), test-bot (Linux x86_64, padded prefix), test-bot (macOS arm64), test-bot (macOS arm64, padded prefix)
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T11:39:35Z head `f99c33f7a9`; removed 2026-11-08T11:48:21Z failed_checks; added 2026-11-08T13:09:28Z head `f99c33f7a9`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 7 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #24527 [landed] 2026-11-07T15:33:30Z Merge pull request #24527 from Homebrew/to-rack-possible-names — 4 files, no match
- #24523 [landed] 2026-11-07T16:15:45Z Merge pull request #24523 from dduugg/audit-typed-options — 3 files, no match

### 346. `Homebrew/brew#24534@2026-11-08T09:47:42Z`
- PR: https://github.com/Homebrew/brew/pull/24534 · removed 2026-11-08T09:47:42Z by github-merge-queue · admitted 2026-11-08T09:30:11Z · group head `56d83eb5387e` · base `3ccfa1d07143`
- PR files (4): `.github/PULL_REQUEST_TEMPLATE.md`, `CONTRIBUTING.md`, `docs/How-To-Open-a-Homebrew-Pull-Request.md`, `docs/Responsible-AI-Usage.md`
- head at attempt `b9c72fa85fa6` (merge-group commit parent); t_ci 2026-11-08T04:26:51Z; head at next event `b9c72fa85fa6`; next event {'at': '2026-11-08T11:39:38Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T11:39:38Z head `b9c72fa85f` → failed_checks; 2026-11-08T13:09:33Z head `b9c72fa85f` → merged
- final: MERGED head `b9c72fa85fa6` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh`
- base delta to merge commit: 13 files
#### Failing jobs
- **CI / bundle and services (macOS)** [failure, attempt 1] failed steps ['Run brew bundle and brew services integration tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468240849/job/128693070125
  - annotation failure `.github`:285 Process completed with exit code 1.
  - annotation failure `.github`:169 rectangle: Download failed for rectangle.
  - annotation failure `.github`:114 Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
✔︎ Cask 1password-cli (2.42.0)
✘ Cask rectangle (2.0.4)
##[error]Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
✔︎ Cask firefox (159.0.1)
==> Installing dependencies for git: brotli, libnghttp2, libnghttp3, ca-certificates, openssl@4, libngtcp2, libpsl, libssh2, lz4, xz, zstd, curl, pcre2, json-c, libunistring and gettext
...
==> Pouring git--2.56.0_2.arm64_tahoe.bottle.tar.gz
🍺  /opt/homebrew/Cellar/git/2.56.0_2: 1,735 files, 66.3MB
##[error]rectangle: Download failed for rectangle.
==> Installing Cask 1password-cli
==> Linking Binary 'op' to '/opt/homebrew/bin/op'
...
The Tcl/Tk GUIs (e.g. gitk, git-gui) are now in the `git-gui` formula.
Subversion interoperability (git-svn) is now in the `git-svn` formula.
Installing rectangle has failed!
Installing visual-studio-code. It is not currently installed.
==> Fetching downloads for: visual-studio-code
...
Unlinking postgresql@15 formula.
Unlinking /opt/homebrew/Cellar/postgresql@15/15.19_1... 1601 symlinks removed.
`brew bundle` failed! 1 Brewfile dependency failed to install
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- **CI / test-bot (Linux arm64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468240849/job/128693070202
  - annotation failure `.github`:96 Process completed with exit code 1.
  - annotation failure `.github`:80 1 problem in 1 formula detected.
  - annotation failure `.github`:54 1 problem in 1 formula detected.
  - annotation warning `.github`:63 Your Homebrew's prefix is not /home/linuxbrew/.linuxbrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
```text
xorg: N/A
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  50af50b9afce25e06f15e80e0d8ebf391986028ef3c11d61fee9879966f9a0fe sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux Homebrew glibc)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468240849/job/128693070222
  - annotation failure `.github`:102 Process completed with exit code 1.
  - annotation failure `.github`:85 1 problem in 1 formula detected.
  - annotation failure `.github`:57 1 problem in 1 formula detected.
  - annotation warning `.github`:114 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation warning `.github`:34 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  d44c91b66f18b33ff99ccc0f357496479eda63f16e6768f0874b4a74418e5aea sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (macOS arm64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468240849/job/128693070223
  - annotation failure `.github`:97 Process completed with exit code 1.
  - annotation failure `.github`:81 1 problem in 1 formula detected.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:57 Your Homebrew's prefix is not /opt/homebrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation warning `.github`:38 Your Homebrew's prefix is not /opt/homebrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation warning `.github`:17 Your Homebrew's prefix is not /opt/homebrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
Rosetta 2: false
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- **CI / test-bot (no Sorbet)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468240849/job/128693070243
  - annotation failure `.github`:98 Process completed with exit code 1.
  - annotation failure `.github`:82 1 problem in 1 formula detected.
  - annotation failure `.github`:56 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  441bcae701a92fcd2af6fee64235b06ad31e170799701785a0f500457189c26f sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux containerless)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468240849/job/128693070252
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:75 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- … 4 more failing jobs: test-bot (Linux arm64), test-bot (Linux x86_64), test-bot (Linux x86_64, padded prefix), test-bot (macOS arm64)
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=cancelled, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24528 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24528 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24528 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T11:39:38Z head `b9c72fa85f`; removed 2026-11-08T11:56:27Z failed_checks; added 2026-11-08T13:09:33Z head `b9c72fa85f`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 347. `Homebrew/brew#24533@2026-11-08T09:52:05Z`
- PR: https://github.com/Homebrew/brew/pull/24533 · removed 2026-11-08T09:52:05Z by github-merge-queue · admitted 2026-11-08T09:32:47Z · group head `424c3f09d3a1` · base `3ccfa1d07143`
- PR files (3): `Library/Homebrew/download_strategy/download_strategy_detector.rb`, `Library/Homebrew/rubocops/shared/url_helper.rb`, `Library/Homebrew/test/rubocops/urls_spec.rb`
- head at attempt `f86f1e1e93d6` (merge-group commit parent); t_ci 2026-11-07T23:28:42Z; head at next event `f86f1e1e93d6`; next event {'at': '2026-11-08T11:39:41Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T11:39:41Z head `f86f1e1e93` → failed_checks; 2026-11-08T13:09:35Z head `f86f1e1e93` → merged
- final: MERGED head `f86f1e1e93d6` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh`
- base delta to merge commit: 17 files
#### Failing jobs
- **CI / bundle and services (macOS)** [failure, attempt 1] failed steps ['Run brew bundle and brew services integration tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468681403/job/128694425050
  - annotation failure `.github`:285 Process completed with exit code 1.
  - annotation failure `.github`:169 rectangle: Download failed for rectangle.
  - annotation failure `.github`:114 Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
✔︎ Cask 1password-cli (2.42.0)
✘ Cask rectangle (2.0.4)
##[error]Download failed on Cask 'rectangle' with message: Download failed: https://github.com/rxhanson/Rectangle/releases/download/v2.0.4/Rectangle2.0.4.dmg
curl: (56) The requested URL returned error: 504
✔︎ Cask firefox (159.0.1)
==> Installing dependencies for git: brotli, libnghttp2, libnghttp3, ca-certificates, openssl@4, libngtcp2, libpsl, libssh2, lz4, xz, zstd, curl, pcre2, json-c, libunistring and gettext
...
==> Pouring git--2.56.0_2.arm64_tahoe.bottle.tar.gz
🍺  /opt/homebrew/Cellar/git/2.56.0_2: 1,735 files, 66.3MB
##[error]rectangle: Download failed for rectangle.
==> Installing Cask 1password-cli
==> Linking Binary 'op' to '/opt/homebrew/bin/op'
...
The Tcl/Tk GUIs (e.g. gitk, git-gui) are now in the `git-gui` formula.
Subversion interoperability (git-svn) is now in the `git-svn` formula.
Installing rectangle has failed!
Installing visual-studio-code. It is not currently installed.
==> Fetching downloads for: visual-studio-code
...
Unlinking postgresql@15 formula.
Unlinking /opt/homebrew/Cellar/postgresql@15/15.19_1... 1601 symlinks removed.
`brew bundle` failed! 1 Brewfile dependency failed to install
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- **CI / test-bot (Linux arm64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468681403/job/128694425187
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:75 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  8995081f6772e1eecb8ce49dcb84a186747c999177d173bd5fd96e7d4640eb2c sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (no Sorbet)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468681403/job/128694425198
  - annotation failure `.github`:91 Process completed with exit code 1.
  - annotation failure `.github`:76 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  69fdee155fe470be9ce942b081192438dd697ee83b1a6bd256fc62288e20c712 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux arm64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468681403/job/128694425207
  - annotation failure `.github`:96 Process completed with exit code 1.
  - annotation failure `.github`:80 1 problem in 1 formula detected.
  - annotation failure `.github`:54 1 problem in 1 formula detected.
  - annotation warning `.github`:63 Your Homebrew's prefix is not /home/linuxbrew/.linuxbrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
```text
xorg: N/A
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  8d3361ec05ccac6734e18d2adf3c68255aa571c0eb1e9bad8f2b9f7fee2cee84 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux x86_64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468681403/job/128694425214
  - annotation failure `.github`:97 Process completed with exit code 1.
  - annotation failure `.github`:81 1 problem in 1 formula detected.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 2 failed steps!
brew audit --formula termbox --online --git --skip-style
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  7c5de85a6dd29813a209f9fbfc8519c179ec4f313f4af1d972270b3182f5a818 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (macOS arm64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42468681403/job/128694425216
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:57 Your Homebrew's prefix is not /opt/homebrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation warning `.github`:38 Your Homebrew's prefix is not /opt/homebrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation warning `.github`:17 Your Homebrew's prefix is not /opt/homebrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
Rosetta 2: false
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable (HTTP status code 504)
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
- … 4 more failing jobs: test-bot (Linux Homebrew glibc), test-bot (Linux containerless), test-bot (Linux x86_64, padded prefix), test-bot (macOS arm64)
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24528 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24528 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24528 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24534 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24534 (unrelated files): CI | bundle and services (macOS) | Run brew bundle and brew services integration tests, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T11:39:41Z head `f86f1e1e93`; removed 2026-11-08T12:05:09Z failed_checks; added 2026-11-08T13:09:35Z head `f86f1e1e93`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 348. `Homebrew/brew#24528@2026-11-08T11:48:21Z`
- PR: https://github.com/Homebrew/brew/pull/24528 · removed 2026-11-08T11:48:21Z by github-merge-queue · admitted 2026-11-08T11:39:35Z · group head `18c52d2fb39d` · base `3ccfa1d07143`
- PR files (13): `Library/Homebrew/bundle/brew.rb`, `Library/Homebrew/bundle/cask.rb`, `Library/Homebrew/bundle/installer.rb`, `Library/Homebrew/cask/artifact/moved.rb`, `Library/Homebrew/cask/installer.rb`, `Library/Homebrew/cask/reinstall.rb`, `Library/Homebrew/cmd/reinstall.rb`, `Library/Homebrew/test/bundle/brew_spec.rb`, `Library/Homebrew/test/bundle/cask_spec.rb`, `Library/Homebrew/test/bundle/installer_spec.rb`, `Library/Homebrew/test/cask/reinstall_spec.rb`, `Library/Homebrew/test/cmd/reinstall_spec.rb`, `completions/zsh/_brew`
- head at attempt `f99c33f7a9be` (merge-group commit parent); t_ci 2026-11-07T14:29:01Z; head at next event `f99c33f7a9be`; next event {'at': '2026-11-08T13:09:28Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T13:09:28Z head `f99c33f7a9` → merged
- final: MERGED head `f99c33f7a9be` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / test-bot (Linux x86_64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42476732524/job/128720133278
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * Stable: The source URL https://github.com/termbox/termbox/archive/refs/tags/v1.1.4.tar.gz is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  37010a9fe60dba01b6aedd708ec06a1d73b7979da19b8dbc0bc6932247818167 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux arm64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42476732524/job/128720133333
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * Stable: The source URL https://github.com/termbox/termbox/archive/refs/tags/v1.1.4.tar.gz is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  560db9f051d205ace82aa10bc3d756df785409d2baf2a8eb365aa7f945ec5942 sh -c "cat /etc/*release | grep ^ID"
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux x86_64) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux arm64) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T13:09:28Z head `f99c33f7a9`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 7 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #24527 [landed] 2026-11-07T15:33:30Z Merge pull request #24527 from Homebrew/to-rack-possible-names — 4 files, no match
- #24523 [landed] 2026-11-07T16:15:45Z Merge pull request #24523 from dduugg/audit-typed-options — 3 files, no match

### 349. `Homebrew/brew#24534@2026-11-08T11:56:27Z`
- PR: https://github.com/Homebrew/brew/pull/24534 · removed 2026-11-08T11:56:27Z by github-merge-queue · admitted 2026-11-08T11:39:38Z · group head `1828fb757b6c` · base `3ccfa1d07143`
- PR files (4): `.github/PULL_REQUEST_TEMPLATE.md`, `CONTRIBUTING.md`, `docs/How-To-Open-a-Homebrew-Pull-Request.md`, `docs/Responsible-AI-Usage.md`
- head at attempt `b9c72fa85fa6` (merge-group commit parent); t_ci 2026-11-08T04:26:51Z; head at next event `b9c72fa85fa6`; next event {'at': '2026-11-08T13:09:33Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T13:09:33Z head `b9c72fa85f` → merged
- final: MERGED head `b9c72fa85fa6` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 13 files
#### Failing jobs
- **CI / test-bot (no Sorbet)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42477348687/job/128721944918
  - annotation failure `.github`:91 Process completed with exit code 1.
  - annotation failure `.github`:76 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  948043bbb082ddabbf22555826bbc8d38553ae3662c09785457264e91df14a57 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux Homebrew glibc)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42477348687/job/128721944979
  - annotation failure `.github`:95 Process completed with exit code 1.
  - annotation failure `.github`:57 1 problem in 1 formula detected.
  - annotation warning `.github`:114 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation warning `.github`:39 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * Stable: The source URL https://github.com/termbox/termbox/archive/refs/tags/v1.1.4.tar.gz is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  237739fbc6e75c214fc6855ba020749af8cc0b682a226cbb437e4b162dd3b037 sh -c "cat /etc/*release | grep ^ID"
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=cancelled, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24528 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24528 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24533 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T13:09:33Z head `b9c72fa85f`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 350. `Homebrew/brew#24533@2026-11-08T12:05:09Z`
- PR: https://github.com/Homebrew/brew/pull/24533 · removed 2026-11-08T12:05:09Z by github-merge-queue · admitted 2026-11-08T11:39:41Z · group head `90153a25d73c` · base `3ccfa1d07143`
- PR files (3): `Library/Homebrew/download_strategy/download_strategy_detector.rb`, `Library/Homebrew/rubocops/shared/url_helper.rb`, `Library/Homebrew/test/rubocops/urls_spec.rb`
- head at attempt `f86f1e1e93d6` (merge-group commit parent); t_ci 2026-11-07T23:28:42Z; head at next event `f86f1e1e93d6`; next event {'at': '2026-11-08T13:09:35Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-08T13:09:35Z head `f86f1e1e93` → merged
- final: MERGED head `f86f1e1e93d6` merged 2026-11-08T13:32:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh`
- base delta to merge commit: 17 files
#### Failing jobs
- **CI / test-bot (Linux x86_64)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42477929267/job/128723738876
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:55 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * Stable: The source URL https://github.com/termbox/termbox/archive/refs/tags/v1.1.4.tar.gz is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  b4d0915a29d9880c97e91116567d8dbafec1938256895e980302c87b4ca435b2 sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux Homebrew glibc)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42477929267/job/128723738939
  - annotation failure `.github`:95 Process completed with exit code 1.
  - annotation failure `.github`:57 1 problem in 1 formula detected.
  - annotation warning `.github`:114 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation warning `.github`:40 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * Stable: The source URL https://github.com/termbox/termbox/archive/refs/tags/v1.1.4.tar.gz is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  3e5719788bc360c18621a9f997ed68e0c5883ca46755a5a9d420c8aa198c6e8f sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux arm64, padded prefix)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42477929267/job/128723738961
  - annotation failure `.github`:89 Process completed with exit code 1.
  - annotation failure `.github`:54 1 problem in 1 formula detected.
  - annotation warning `.github`:63 Your Homebrew's prefix is not /home/linuxbrew/.linuxbrew.

Some of Homebrew's bottles (binary packages) cannot be used with this prefix.

Consider uninstalling Homebrew and reinstalling into the default prefix.
```text
xorg: N/A
==> brew doctor
==> FAILED
##[group]Full doctor output
Please note that these warnings are just used to help the Homebrew maintainers
...
Read the above document before opening any issues or PRs.
##[endgroup]
Warning: 1 failed step ignored!
brew doctor
##[group]Run test_bot_args=(--only-formulae)
...
==> brew style --formula termbox
==> brew audit --formula termbox --online --git --skip-style
==> FAILED
##[group]Full audit --formula termbox --online --git --skip-style output
termbox
  * The homepage URL https://github.com/termbox/termbox is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json termbox --force-core-tap
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula termbox --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
##[command]/usr/bin/docker exec  16302126ccc6c8cd6e38da91f16273b234ef7aee3eecd0ffacb8d74c5f43dcec sh -c "cat /etc/*release | grep ^ID"
```
- **CI / test-bot (Linux containerless)** [failure, attempt 1] failed steps ['Run brew test-bot formulae'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/42477929267/job/128723738964
  - annotation failure `.github`:90 Process completed with exit code 1.
  - annotation failure `.github`:75 1 problem in 1 formula detected.
  - annotation warning `.github`:24 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
==> brew style --formula bats-core
==> brew audit --formula bats-core --online --git --skip-style
==> FAILED
##[group]Full audit --formula bats-core --online --git --skip-style output
bats-core
  * The homepage URL https://github.com/bats-core/bats-core is not reachable
##[error]1 problem in 1 formula detected.
##[endgroup]
==> brew bottle --verbose --json bats-core --force-core-tap --only-json-tab
...
==> brew install --formula --only-dependencies --include-test bats-core

==> Skipped or failed formulae:
Error: 1 failed step!
brew audit --formula bats-core --online --git --skip-style
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/c262868c096d909fc278daa87ed9772967331ea3/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24528 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24528 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24528 (unrelated files): CI | test-bot (Linux x86_64) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae, #24534 (unrelated files): CI | test-bot (Linux Homebrew glibc) | Run brew test-bot formulae
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-08T13:09:35Z head `f86f1e1e93`; removed 2026-11-08T13:32:05Z merged; merged 2026-11-08T13:32:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 351. `Homebrew/brew#24569@2026-11-11T13:48:59Z`
- PR: https://github.com/Homebrew/brew/pull/24569 · removed 2026-11-11T13:48:59Z by github-merge-queue · admitted 2026-11-11T13:45:49Z · group head `3fc09593937c` · base `2ea376f7715e`
- PR files (2): `Library/Homebrew/test/version_spec.rb`, `Library/Homebrew/version.rb`
- head at attempt `c5039422255b` (merge-group commit parent); t_ci 2026-11-11T12:38:30Z; head at next event `c5039422255b`; next event {'at': '2026-11-12T14:11:27Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-12T14:11:27Z head `c503942225` → merged
- final: MERGED head `c5039422255b` merged 2026-11-12T14:36:13Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 43 files
#### Failing jobs
- **CI / test-bot (Linux Homebrew glibc)** [failure, attempt 1] failed steps ["Install Homebrew and Homebrew's dependencies"] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/43032111869/job/130562753133
  - annotation failure `.github`:86 Process completed with exit code 100.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Fetched 14.1 MB in 15s (938 kB/s)
Reading package lists...
W: Failed to fetch http://archive.ubuntu.com/ubuntu/dists/jammy/InRelease  Could not resolve 'archive.ubuntu.com'
W: Failed to fetch http://archive.ubuntu.com/ubuntu/dists/jammy-updates/InRelease  Could not resolve 'archive.ubuntu.com'
W: Failed to fetch http://archive.ubuntu.com/ubuntu/dists/jammy-backports/InRelease  Could not resolve 'archive.ubuntu.com'
W: Some index files failed to download. They have been ignored, or old ones used instead.
+ apt-get install -y --no-install-recommends bzip2 ca-certificates curl file g++ git-core jq less locales make netbase patch procps sudo uuid-runtime tzdata
Reading package lists...
...
E: Package 'netbase' has no installation candidate
E: Package 'patch' has no installation candidate
##[error]Process completed with exit code 100.
Stop and remove container: 6083d4e6914d43d792cee0eed85118ab_ubuntu2204_cc3b3e
##[command]/usr/bin/docker rm --force 7fb31ecf6074464508ea3d98aff9f88e638b73949fd0d0db21832e61faa6b737
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-12T14:11:27Z head `c503942225`; removed 2026-11-12T14:36:12Z merged; merged 2026-11-12T14:36:13Z
#### Comments (removal → next admission or +7 d)
- 2026-11-12T13:58:30Z **hyuraku** (MEMBER): @MikeMcQuaid  ⏎ The merge queue run failed on an infra flake (the Linux test-bot container couldn't resolve `archive.ubuntu.com` during `apt-get`), so it was removed from the queue. Could this be re-added? Thanks!
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 352. `Homebrew/brew#24616@2026-11-15T14:28:43Z`
- PR: https://github.com/Homebrew/brew/pull/24616 · removed 2026-11-15T14:28:43Z by github-merge-queue · admitted 2026-11-15T14:09:27Z · group head `6aa7711e33ec` · base `530ddbe02612`
- PR files (3): `Library/Homebrew/dev-cmd/bump.rb`, `Library/Homebrew/livecheck/livecheck.rb`, `Library/Homebrew/test/dev-cmd/bump_spec.rb`
- head at attempt `186c3c052c7e` (merge-group commit parent); t_ci 2026-11-15T05:37:16Z; head at next event `186c3c052c7e`; next event {'at': '2026-11-15T14:46:06Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-15T14:46:06Z head `186c3c052c` → failed_checks; 2026-11-16T15:07:45Z head `b34b8015d4` → merged
- final: MERGED head `b34b8015d46a` merged 2026-11-16T15:31:42Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh`, `vendor/bundle/ruby/4.0.0/gems/rubocop-md-2.0.4/config/default.yml`
- base delta to merge commit: 122 files
#### Failing jobs
- **CI / syntax** [failure, attempt 1] failed steps ['Run brew style'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/43722804493/job/132838229082
  - annotation failure `.github`:40 Process completed with exit code 1.
  - annotation warning `.github`:36 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation warning `.github`:35 Failed to verify attestation. Retrying in 1s...
  - annotation warning `.github`:34 Failed to verify attestation. Retrying in 1s...
  - annotation warning `.github`:33 Failed to verify attestation. Retrying in 1s...
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: Linux-rubygems-syntax-78b48e529dbc5042dc456b72a37d191ff43b11ce4806fbb521987bf2d832d449
Received 34018300 of 34018300 (100.0%), 50.6 MBs/sec
Cache Size: ~32 MB (34018300 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/e8ac4f66-f494-4f14-a58a-8e702f83ddf1/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
✔︎ Bottle Manifest libffi (3.8.1)
✔︎ Bottle Manifest gmp (6.3.0)
##[warning]Failed to verify attestation. Retrying in 1s...
##[warning]Failed to verify attestation. Retrying in 1s...
##[warning]Failed to verify attestation. Retrying in 1s...
##[warning]Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
✔︎ Bottle gmp (6.3.0)
...
##[endgroup]
Cache hit for restore-key: syntax-style-cache-1cd7b3e1341b257955f5d31106637d7696019129
Received 921712 of 921712 (100.0%), 3.1 MBs/sec
Cache Size: ~1 MB (921712 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/588a195a-e5f8-47a8-a4ca-c0ccf5ad2545/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
obsolete parameter `IgnoredPatterns` (for `Layout/LineLength`) found in vendor/bundle/ruby/4.0.0/gems/rubocop-md-2.0.4/config/default.yml
`IgnoredPatterns` has been renamed to `AllowedPatterns`.
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-15T14:46:06Z head `186c3c052c`; removed 2026-11-15T14:54:22Z failed_checks; added 2026-11-16T15:07:45Z head `b34b8015d4`; removed 2026-11-16T15:31:41Z merged; merged 2026-11-16T15:31:42Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 84 files
artefact matches in base files: none
#### Candidate partners (10: landed in (t_ci, group creation] + in flight ahead)
- #24615 [in_flight]   — 2 files, no match
- #24603 [in_flight]   — 14 files, no match
- #24610 [in_flight]   — 11 files, no match
- #24608 [in_flight]   — 16 files, no match
- #24602 [in_flight]   — 47 files, no match
- #24608 [landed] 2026-11-15T13:55:42Z Merge pull request #24608 from Homebrew/rubocop-block-nesting-limit — 16 files, no match
- #24602 [landed] 2026-11-15T13:55:42Z Merge pull request #24602 from Homebrew/rubocop-remaining-todos — 47 files, no match
- #24610 [landed] 2026-11-15T13:56:25Z Merge pull request #24610 from Homebrew/cask-rss-feeds — 11 files, no match
- #24603 [landed] 2026-11-15T13:57:05Z Merge pull request #24603 from Homebrew/bottle-manifest-digest — 14 files, no match
- #24615 [landed] 2026-11-15T14:06:01Z Merge pull request #24615 from Homebrew/upgrade-named-pinned-cask-list — 2 files, no match

### 353. `Homebrew/brew#24616@2026-11-15T14:54:22Z`
- PR: https://github.com/Homebrew/brew/pull/24616 · removed 2026-11-15T14:54:22Z by github-merge-queue · admitted 2026-11-15T14:46:06Z · group head `fc27b561884a` · base `530776557d3c`
- PR files (3): `Library/Homebrew/dev-cmd/bump.rb`, `Library/Homebrew/livecheck/livecheck.rb`, `Library/Homebrew/test/dev-cmd/bump_spec.rb`
- head at attempt `186c3c052c7e` (merge-group commit parent); t_ci 2026-11-15T05:37:16Z; head at next event `b34b8015d46a`; next event {'at': '2026-11-16T15:07:45Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-16T15:07:45Z head `b34b8015d4` → merged
- final: MERGED head `b34b8015d46a` merged 2026-11-16T15:31:42Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh`, `packages.arm64_linux.jws.json`, `vendor/bundle/ruby/4.0.0/gems/rubocop-md-2.0.4/config/default.yml`
- base delta to merge commit: 120 files
#### Failing jobs
- **CI / syntax** [failure, attempt 1] failed steps ['Run brew style'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/43726172116/job/132848466685
  - annotation failure `.github`:40 Process completed with exit code 1.
  - annotation warning `.github`:33 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: Linux-rubygems-syntax-78b48e529dbc5042dc456b72a37d191ff43b11ce4806fbb521987bf2d832d449
Received 34018300 of 34018300 (100.0%), 74.4 MBs/sec
Cache Size: ~32 MB (34018300 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/43e246e6-d8ac-4fdd-ae6a-02f11ebe11d7/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: syntax-style-cache-530ddbe026123381eae458a612f1a6e35f924cbe
Received 604023 of 604023 (100.0%), 4.1 MBs/sec
Cache Size: ~1 MB (604023 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/722995fb-2775-4274-99bf-4dd3097b81ce/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
obsolete parameter `IgnoredPatterns` (for `Layout/LineLength`) found in vendor/bundle/ruby/4.0.0/gems/rubocop-md-2.0.4/config/default.yml
`IgnoredPatterns` has been renamed to `AllowedPatterns`.
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh false
```
- **Docker / docker (arm64 Ubuntu 26.04)** [failure, attempt 1] failed steps ['Build Docker image'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/43726172142/job/132848529645
  - annotation failure `.github`:334 buildx failed with: failed to build: failed to solve: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linux
```text
#15 1.778 ==> Downloading Homebrew API data
#15 14.48 ✘ JSON API packages.arm64_linux.jws.json
#15 14.48 Error: Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/7.0.13-154-gfc27b56\ \(Linux\;\ arm64\ Ubuntu\ 26.04.1\ LTS\)\ curl/8.18.0 --header Accept-Language:\ en --fail --progress-bar --silent --remote-time --output /home/linuxbrew/.cache/Homebrew/api/internal/package
#15 14.48 000
#15 ERROR: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .linuxbrew/Homebrew remote set-url origin https://github.com/Homebrew/brew   && git -C .linuxbrew/Homebrew fetch orig
------
 > [stage-0 7/7] RUN --mount=type=cache,target=/home/linuxbrew/.cache,uid="1000"   --mount=type=cache,target=/home/linuxbrew/.bundle,uid="1000"   mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .l
...
1.778 ==> Downloading Homebrew API data
14.48 ✘ JSON API packages.arm64_linux.jws.json
14.48 Error: Failure while executing; `/usr/bin/env /home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/shims/shared/curl --disable --cookie /dev/null --globoff --user-agent Linuxbrew/7.0.13-154-gfc27b56\ \(Linux\;\ arm64\ Ubuntu\ 26.04.1\ LTS\)\ curl/8.18.0 --header Accept-Language:\ en --fail --progress-bar --silent --remote-time --output /home/linuxbrew/.cache/Homebrew/api/internal/packages.ar
14.48 000
------
...
 109 |     
--------------------
ERROR: failed to build: failed to solve: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .linuxbrew/Homebrew remote set-url origin https://github.com/Homebrew/brew   && git -C 
##[group]Reference
builder-13c3f5d6-a494-45ff-9039-c97bdf5baa89/builder-13c3f5d6-a494-45ff-9039-c97bdf5baa890/5pe83kcwzauzxbf1k21zwe92y
...
Build summary supported!
##[endgroup]
##[error]buildx failed with: failed to build: failed to solve: process "/bin/sh -c mkdir -p   .linuxbrew/bin   .linuxbrew/etc   .linuxbrew/include   .linuxbrew/lib   .linuxbrew/opt   .linuxbrew/sbin   .linuxbrew/share   .linuxbrew/var/homebrew/linked   .linuxbrew/Cellar   && ln -s ../Homebrew/bin/brew .linuxbrew/bin/brew   && git -C .linuxbrew/Homebrew remote set-url origin https://github.com/Home
Post job cleanup.
##[group]Generating build summary
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24618 (unrelated files): CI | syntax | Run brew style
#### Follow-up commits (removal → next admission/merge)
- 2026-11-16T11:03:05Z commit `b34b8015d4` parents=1 bump: share release cooldown selection — files: `Library/Homebrew/dev-cmd/bump.rb`, `Library/Homebrew/test/dev-cmd/bump_spec.rb`
#### Later queue events
added 2026-11-16T15:07:45Z head `b34b8015d4`; removed 2026-11-16T15:31:41Z merged; merged 2026-11-16T15:31:42Z
#### Comments (removal → next admission or +7 d)
- 2026-11-15T19:36:55Z **daeho-ro** (MEMBER): Sure, I will
- 2026-11-16T11:10:43Z **daeho-ro** (MEMBER): Since this PR is stuck at syntax check step, I thought it is better to apply the follow up here. 
#### Base since merge base (compare head…group base): ahead_by 12, 86 files
artefact matches in base files: none
#### Candidate partners (7: landed in (t_ci, group creation] + in flight ahead)
- #24618 [in_flight]   — 2 files, no match
- #24608 [landed] 2026-11-15T13:55:42Z Merge pull request #24608 from Homebrew/rubocop-block-nesting-limit — 16 files, no match
- #24602 [landed] 2026-11-15T13:55:42Z Merge pull request #24602 from Homebrew/rubocop-remaining-todos — 47 files, no match
- #24610 [landed] 2026-11-15T13:56:25Z Merge pull request #24610 from Homebrew/cask-rss-feeds — 11 files, no match
- #24603 [landed] 2026-11-15T13:57:05Z Merge pull request #24603 from Homebrew/bottle-manifest-digest — 14 files, no match
- #24615 [landed] 2026-11-15T14:06:01Z Merge pull request #24615 from Homebrew/upgrade-named-pinned-cask-list — 2 files, no match
- #24618 [landed] 2026-11-15T14:18:20Z Merge pull request #24618 from hyuraku/autoremove-keep-ambiguous-build-deps — 2 files, no match

### 354. `Homebrew/brew#24661@2026-11-18T11:13:27Z`
- PR: https://github.com/Homebrew/brew/pull/24661 · removed 2026-11-18T11:13:27Z by github-merge-queue · admitted 2026-11-18T10:42:09Z · group head `042e680e83ff` · base `923f19762b78`
- PR files (6): `Library/Homebrew/cmd/upgrade.rb`, `Library/Homebrew/install.rb`, `Library/Homebrew/test/cmd/install_spec.rb`, `Library/Homebrew/test/cmd/upgrade_spec.rb`, `Library/Homebrew/test/install_spec.rb`, `Library/Homebrew/upgrade.rb`
- head at attempt `c093b0a112f1` (merge-group commit parent); t_ci 2026-11-18T10:02:57Z; head at next event `c093b0a112f1`; next event {'at': '2026-11-18T11:23:38Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-18T11:23:38Z head `c093b0a112` → merged
- final: MERGED head `c093b0a112f1` merged 2026-11-18T11:47:55Z
- facts: runs found True; bad run conclusions ['cancelled']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 1/2)** [cancelled, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/44287922371/job/134745302748
  - annotation failure `.github`:1 The job has exceeded the maximum execution time of 30m0s
  - annotation failure `.github`:211 The operation was canceled.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:92 Homebrew::Bundle::Winget with U+201A in executable and export paths preserves literal arguments through native export and list

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:97 Homebrew::Bundle::Winget with U+201A in executable and export paths writes the canonical empty export as BOM-free UTF-8

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:97 Homebrew::Bundle::Winget with U+201B in executable and export paths writes the canonical empty export as BOM-free UTF-8

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:92 Homebrew::Bundle::Winget with U+201B in executable and export paths preserves literal arguments through native export and list

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:41 Homebrew::Bundle::Winget reads all configured sources through native execution with Unicode names

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/opt/homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:62 Homebrew::Bundle::Winget rejects the no-applications status for list

Skipped: Requires WSL and Windows PowerShell 5.1.
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-6242551415c75326c537ff83fff4777e93a49605b185041a8047b4ba1dbcfaa1
Received 0 of 44815648 (0.0%), 0.0 MBs/sec
Received 44815648 of 44815648 (100.0%), 24.7 MBs/sec
Cache Size: ~43 MB (44815648 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/6506480e-83fd-420b-b23d-d8471cdc71b0/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) Homebrew::Bundle::Winget rejects native failure 0x80070000 (zero low byte) without truncating its status
...
  
Read the above document before opening any issues or PRs.
##[error]The operation was canceled.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-18T11:23:38Z head `c093b0a112`; removed 2026-11-18T11:47:54Z merged; merged 2026-11-18T11:47:55Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 355. `Homebrew/brew#24670@2026-11-18T16:56:05Z`
- PR: https://github.com/Homebrew/brew/pull/24670 · removed 2026-11-18T16:56:05Z by github-merge-queue · admitted 2026-11-18T16:31:02Z · group head `7e201da021e6` · base `996df689e828`
- PR files (2): `Library/Homebrew/dependencies_helpers.rb`, `Library/Homebrew/test/dependencies_helpers_spec.rb`
- head at attempt `063d8a9c0e3b` (merge-group commit parent); t_ci 2026-11-18T13:14:18Z; head at next event `063d8a9c0e3b`; next event {'at': '2026-11-19T09:13:54Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-19T09:13:54Z head `063d8a9c0e` → merged
- final: MERGED head `063d8a9c0e3b` merged 2026-11-19T09:40:03Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/utils/executable_selection_spec.rb`
- base delta to merge commit: 20 files
#### Failing jobs
- **CI / tests (macOS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/44348201178/job/134956280347
  - annotation failure `.github`:136 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/utils/executable_selection_spec.rb`:87 Executable selection with svn uses the system tool when Homebrew is too old

Failure/Error: expect(select_tool(tool).stdout).to eq(system_tool.to_s)

  expected: #<Encoding:UTF-8> "/private/tmp/homebrew-tests-20261118-9154-2v7olf/temp/d20261118-9154-nji5xz/usr/bin/svn"
       got: #<Encoding:US-ASCI
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-6242551415c75326c537ff83fff4777e93a49605b185041a8047b4ba1dbcfaa1
Received 44815648 of 44815648 (100.0%), 40.3 MBs/sec
Cache Size: ~43 MB (44815648 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/b0a1babf-21a2-4a60-bbf8-f72eecf4306a/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 29394
.F
##[error]Executable selection with svn uses the system tool when Homebrew is too old

Failure/Error: expect(select_tool(tool).stdout).to eq(system_tool.to_s)

  expected: #<Encoding:UTF-8> "/private/tmp/homebrew-tests-20261118-9154-2v7olf/temp/d20261118-9154-nji5xz/usr/bin/svn"
       got: #<Encoding:US-ASCII> ""

...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Executable selection with svn uses the system tool when Homebrew is too old
     Failure/Error: expect(select_tool(tool).stdout).to eq(system_tool.to_s)

       expected: #<Encoding:UTF-8> "/private/tmp/homebrew-tests-20261118-9154-2v7olf/temp/d20261118-9154-nji5xz/usr/bin/svn"
            got: #<Encoding:US-ASCII> ""

...
Line Coverage: 68.88% (54540 / 79184)
Branch Coverage: 44.81% (14727 / 32867)
Tests Failed



Took 1052 seconds (17:32)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh false
```
- **Licenses / licenses** [failure, attempt 1] failed steps ['Check licences'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/44348201533/job/134956281460
  - annotation failure `.github`:12 Process completed with exit code 1.
  - annotation warning `.github`:11 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: git-pkgs-metadata-v1-c2be56e68eb64b35ba762827b62a7ec484c53a6cb7fce79c336efdd5c777ab6d
Received 288120 of 288120 (100.0%), 1.1 MBs/sec
Cache Size: ~0 MB (288120 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/162cddcf-8673-4853-8ed9-702c254a3bcd/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Denied licences: AGPL-1.0-only,AGPL-1.0-or-later,AGPL-3.0-only,AGPL-3.0-or-later
git pkgs licenses failed:
Error: looking up packages: bulk lookup: Post "https://packages.ecosyste.ms/api/v1/packages/bulk_lookup": net/http: request canceled (Client.Timeout exceeded while awaiting headers)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/63a2d4d8d4193eab3e62b1b782ff3ab8408f5b29/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (Linux)=success, analytics (macOS)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (Linux)=success, cask audit (macOS)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, formula audit=success, generate-tags=success, manage=success, manage=success, merge=skipped, syntax=success, syntax=success, tap syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=cancelled, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (Linux)=success, update-test (macOS)=success, update-test (macOS)=success, upload_sarif=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-19T09:13:54Z head `063d8a9c0e`; removed 2026-11-19T09:40:02Z merged; merged 2026-11-19T09:40:03Z
#### Comments (removal → next admission or +7 d)
- 2026-11-19T09:13:45Z **MikeMcQuaid** (MEMBER): Thanks!
#### Base since merge base (compare head…group base): ahead_by 8, 10 files
artefact matches in base files: none
#### Candidate partners (3: landed in (t_ci, group creation] + in flight ahead)
- #24666 [landed] 2026-11-18T14:54:26Z Merge pull request #24666 from Homebrew/create-cask-cache — 4 files, no match
- #24667 [landed] 2026-11-18T15:28:57Z Merge pull request #24667 from Homebrew/issue_24663_cleanup — 4 files, no match
- #24659 [landed] 2026-11-18T15:41:48Z Merge pull request #24659 from Homebrew/fix-fetch-all-platform — 2 files, no match

### 356. `Homebrew/brew#24709@2026-11-20T15:07:00Z`
- PR: https://github.com/Homebrew/brew/pull/24709 · removed 2026-11-20T15:07:00Z by github-merge-queue · admitted 2026-11-20T14:36:05Z · group head `2724ef11593b` · base `3758a99942ac`
- PR files (2): `Library/Homebrew/cask/cask.rb`, `Library/Homebrew/test/cask/cask_spec.rb`
- head at attempt `d156f72d79fc` (merge-group commit parent); t_ci 2026-11-20T12:26:08Z; head at next event `d156f72d79fc`; next event {'at': '2026-11-20T15:20:56Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-20T15:20:56Z head `d156f72d79` → merged
- final: MERGED head `d156f72d79fc` merged 2026-11-20T15:45:06Z
- facts: runs found True; bad run conclusions ['cancelled']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/utils/pypi_spec.rb`, `test/cmd/shellenv_spec.rb`, `test/cmd/upgrade_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (generic OS, 2/2)** [cancelled, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/44755040551/job/136352424280
  - annotation failure `.github`:1 The job has exceeded the maximum execution time of 30m0s
  - annotation failure `.github`:459 The operation was canceled.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:97 Homebrew::Bundle::Winget with U+201B in executable and export paths writes the canonical empty export as BOM-free UTF-8

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:41 Homebrew::Bundle::Winget reads all configured sources through native execution with Unicode names

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:62 Homebrew::Bundle::Winget rejects the no-applications status for list

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:48 Homebrew::Bundle::Winget rejects native failure 0x80070000 (zero low byte) without truncating its status

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:56 Homebrew::Bundle::Winget accepts the exact no-applications status for export

Skipped: Requires WSL and Windows PowerShell 5.1.
  - annotation warning `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/bundle/winget_native_spec.rb`:69 Homebrew::Bundle::Winget propagates failure to write the canonical empty export

Skipped: Requires WSL and Windows PowerShell 5.1.
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-72dea8583f50475a14796396eb1f54dd2de840243377184e2664f1da71a34207
Received 40778792 of 40778792 (100.0%), 153.7 MBs/sec
Cache Size: ~39 MB (40778792 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/58cd3412-31c3-4515-9c99-baf774f42720/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
...........................................................................................................................................................................................................................................................

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) PyPI.pip_report passes proxy settings into the sandbox
...
  brew shellenv prepends default man directories in pwsh
    6.34 seconds ./test/cmd/shellenv_spec.rb:115
  Homebrew::Cmd::UpgradeCmd does not upgrade a Formula whose download has a checksum mismatch
    5.95 seconds ./test/cmd/upgrade_spec.rb:181
  RuboCop when calling `rubocop` outside of the Homebrew environment loads all Formula cops without errors
...

Randomized with seed 23575
##[error]The operation was canceled.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-20T15:20:56Z head `d156f72d79`; removed 2026-11-20T15:45:05Z merged; merged 2026-11-20T15:45:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 7, 41 files
artefact matches in base files: none
#### Candidate partners (6: landed in (t_ci, group creation] + in flight ahead)
- #24714 [in_flight]   — 3 files, no match
- #24704 [in_flight]   — 30 files, no match
- #24703 [in_flight]   — 11 files, no match
- #24703 [landed] 2026-11-20T14:34:02Z Merge pull request #24703 from Homebrew/package-lifecycle-precedence — 11 files, no match
- #24704 [landed] 2026-11-20T14:34:03Z Merge pull request #24704 from Homebrew/share-autobump-dsl — 30 files, no match
- #24714 [landed] 2026-11-20T14:34:46Z Merge pull request #24714 from Homebrew/order-prerelease-suffixes — 3 files, no match

### 357. `Homebrew/brew#24715@2026-11-21T10:30:52Z`
- PR: https://github.com/Homebrew/brew/pull/24715 · removed 2026-11-21T10:30:52Z by github-merge-queue · admitted 2026-11-21T10:10:45Z · group head `8e93aeb02a72` · base `20e97c73d3d6`
- PR files (18): `Library/Homebrew/.rubocop.yml`, `Library/Homebrew/attestation.rb`, `Library/Homebrew/attestation/verifier.rb`, `Library/Homebrew/dev-cmd/generate-internal-api.rb`, `Library/Homebrew/dev-cmd/pr-upload.rb`, `Library/Homebrew/formula_auditor.rb`, `Library/Homebrew/github_packages.rb`, `Library/Homebrew/plans/sigstore-attestations.md`, `Library/Homebrew/resource.rb`, `Library/Homebrew/test/attestation_spec.rb`, `Library/Homebrew/test/dev-cmd/generate-internal-api_spec.rb`, `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/formula_auditor_spec.rb`, `Library/Homebrew/test/github_packages_spec.rb`, `Library/Homebrew/test/resource_spec.rb`, `Library/Homebrew/test/support/fixtures/attestation/backfill-branch.json`, `Library/Homebrew/test/support/fixtures/attestation/publish-commit-bottles-master.json`, `docs/Bottles.md`
- head at attempt `cbfeffe1b889` (merge-group commit parent); t_ci 2026-11-21T09:00:41Z; head at next event `25df8fb4501d`; next event {'at': '2026-11-21T10:59:17Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-21T10:59:17Z head `25df8fb450` → merged
- final: MERGED head `25df8fb4501d` merged 2026-11-21T11:21:50Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh`, `test/github_packages_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / syntax** [failure, attempt 1] failed steps ['Run brew style'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/44893086478/job/136812905713
  - annotation failure `.github`:26 Process completed with exit code 1.
  - annotation warning `.github`:31 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
##[endgroup]
Cache hit for: Linux-rubygems-syntax-72dea8583f50475a14796396eb1f54dd2de840243377184e2664f1da71a34207
Received 33798087 of 33798087 (100.0%), 58.1 MBs/sec
Cache Size: ~32 MB (33798087 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/b853e3a9-942b-4008-b030-c9b13edec3c9/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: syntax-style-cache-e40c695f619441e4c13b6cf51f8f0484ea091dd5
Received 940392 of 940392 (100.0%), 2.9 MBs/sec
Cache Size: ~1 MB (940392 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/e4545b2a-e7e4-403c-97e1-94e87c3fa36f/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
                                                    ^
test/github_packages_spec.rb:179:62: C: [Correctable] Homebrew/MultilineMethodChain: Keep one dotted call per line in a multiline chain.
        .with(any_args, hash_including(warn_on_error: false)).and_return(["foo", nil])
                                                             ^

2124 files inspected, 3 offenses detected, 3 offenses autocorrectable
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, autogenerated=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-11-21T10:34:51Z commit `25df8fb450` parents=1 Enforce the attestation trust policy — files: `Library/Homebrew/.rubocop.yml`, `Library/Homebrew/attestation.rb`, `Library/Homebrew/attestation/verifier.rb`, `Library/Homebrew/dev-cmd/generate-internal-api.rb`, `Library/Homebrew/dev-cmd/pr-upload.rb`, `Library/Homebrew/formula_auditor.rb`, `Library/Homebrew/github_packages.rb`, `Library/Homebrew/plans/sigstore-attestations.md`, `Library/Homebrew/resource.rb`, `Library/Homebrew/test/attestation_spec.rb`, `Library/Homebrew/test/dev-cmd/generate-internal-api_spec.rb`, `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/formula_auditor_spec.rb`, `Library/Homebrew/test/github_packages_spec.rb`, `Library/Homebrew/test/resource_spec.rb` …
- 2026-11-21T10:34:57Z force_push `25df8fb450` parents=1 Enforce the attestation trust policy — files: `Library/Homebrew/.rubocop.yml`, `Library/Homebrew/attestation.rb`, `Library/Homebrew/attestation/verifier.rb`, `Library/Homebrew/dev-cmd/generate-internal-api.rb`, `Library/Homebrew/dev-cmd/pr-upload.rb`, `Library/Homebrew/formula_auditor.rb`, `Library/Homebrew/github_packages.rb`, `Library/Homebrew/plans/sigstore-attestations.md`, `Library/Homebrew/resource.rb`, `Library/Homebrew/test/attestation_spec.rb`, `Library/Homebrew/test/dev-cmd/generate-internal-api_spec.rb`, `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/formula_auditor_spec.rb`, `Library/Homebrew/test/github_packages_spec.rb`, `Library/Homebrew/test/resource_spec.rb` …
#### Later queue events
added 2026-11-21T10:59:17Z head `25df8fb450`; merged 2026-11-21T11:21:50Z; removed 2026-11-21T11:21:50Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 124 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #24717 [in_flight]   — **matches: `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/formula_auditor_spec.rb`**
- #24717 [landed] 2026-11-21T10:09:43Z Merge pull request #24717 from Homebrew/enable-multiline-method-chain — **matches: `Library/Homebrew/test/dev-cmd/pr-upload_spec.rb`, `Library/Homebrew/test/formula_auditor_spec.rb`**

### 358. `Homebrew/brew#24798@2026-11-26T05:26:29Z`
- PR: https://github.com/Homebrew/brew/pull/24798 · removed 2026-11-26T05:26:29Z by github-merge-queue · admitted 2026-11-26T05:13:52Z · group head `ffa0e65c1e9e` · base `038f8a18bc31`
- PR files (1): `.github/workflows/tests.yml`
- head at attempt `fae9ad8e284a` (merge-group commit parent); t_ci 2026-11-26T04:39:23Z; head at next event `fae9ad8e284a`; next event {'at': '2026-11-26T17:51:05Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-26T17:51:05Z head `fae9ad8e28` → merged
- final: MERGED head `fae9ad8e284a` merged 2026-11-26T18:03:49Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cask/tab_spec.rb`, `home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb`, `test/cask/lifecycle_temp_spec.rb`, `var/tmp/homebrew-tests-20261126-7291-2iqbnk/prefix/Library/Taps/homebrew/homebrew-cask/Casks/local-caffeine.rb`
- base delta to merge commit: 58 files
#### Failing jobs
- **CI / tests (no Sorbet)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/45760246257/job/139708289441
  - annotation failure `.github`:193 Process completed with exit code 1.
  - annotation failure `/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/test/cask/tab_spec.rb`:254 Cask::Tab::create creates a cask Tab

Failure/Error:
  expect(tab.source).to eq({
    "path"         => "#{CoreCaskTap.instance.path}/Casks/local-caffeine.rb",
    "tap"          => CoreCaskTap.instance.name,
    "tap_git_head" => nil,
    "version"      => "1.2.3",
  })

  expected: {"path" => "/va
  - annotation warning `.github`:46 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
##[endgroup]
Cache hit for: ubuntu-24.04-tests-rubygems-72dea8583f50475a14796396eb1f54dd2de840243377184e2664f1da71a34207
Received 0 of 40805679 (0.0%), 0.0 MBs/sec
Received 40805679 of 40805679 (100.0%), 24.1 MBs/sec
Cache Size: ~39 MB (40805679 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/a053e185-1d70-4791-8d73-cc40c0813255/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Get:18 http://us-east-2.ec2.archive.ubuntu.com/ubuntu noble-security/universe Translation-en [249 kB]
Get:19 http://us-east-2.ec2.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [1842 kB]
Get:20 http://us-east-2.ec2.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [429 kB]
Fetched 13.6 MB in 2s (7603 kB/s)
Reading package lists...
...
##[endgroup]
Cache hit for restore-key: tests-no-sorbet-linux-parallel-runtime-45727051297-1
Received 13588 of 13588 (100.0%), 0.0 MBs/sec
Cache Size: ~0 MB (13588 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/85762b97-a14f-4723-b789-2f32e94569cb/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...

Top 3 slowest examples (35.94 seconds, 6.7% of total time):
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    13.52 seconds ./test/cask/lifecycle_temp_spec.rb:119
  Cask::Installer shares a private temporary directory until restoration, then removes it
    11.55 seconds ./test/cask/lifecycle_temp_spec.rb:99
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    10.88 seconds ./test/cask/lifecycle_temp_spec.rb:119

...
/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class has duplicated range: /[\s\p{Z}]+/

Tests Failed
Randomized with seed 43383
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Cask::Tab::create creates a cask Tab

Failure/Error:
...
  })

  expected: {"path" => "/var/tmp/homebrew-tests-20261126-7291-2iqbnk/prefix/Library/Taps/homebrew/homebrew-cask/Casks/local-caffeine.rb", "tap" => "homebrew/cask", "tap_git_head" => nil, "version" => "1.2.3"}
       got: {"path" => "/var/tmp/homebrew-tests-20261126-7291-2iqbnk/prefix/Library/Taps/homebrew/homebrew-cask/Casks/local-caffeine.rb", "tap" => "homebrew/cask", "tap_git_head" => "e66af8e3b0b5acf220c1392270869e37238632dc", "version" => "1.2.3"}

...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Cask::Tab::create creates a cask Tab
...
       })

       expected: {"path" => "/var/tmp/homebrew-tests-20261126-7291-2iqbnk/prefix/Library/Taps/homebrew/homebrew-cask/Casks/local-caffeine.rb", "tap" => "homebrew/cask", "tap_git_head" => nil, "version" => "1.2.3"}
            got: {"path" => "/var/tmp/homebrew-tests-20261126-7291-2iqbnk/prefix/Library/Taps/homebrew/homebrew-cask/Casks/local-caffeine.rb", "tap" => "homebrew/cask", "tap_git_head" => "e66af8e3b0b5acf220c1392270869e37238632dc", "version" => "1.2.3"}

...

Took 632 seconds (10:32)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-26T17:51:05Z head `fae9ad8e28`; removed 2026-11-26T18:03:48Z merged; merged 2026-11-26T18:03:49Z
#### Comments (removal → next admission or +7 d)
- 2026-11-26T17:50:55Z **MikeMcQuaid** (MEMBER): Thanks!
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 359. `Homebrew/brew#24795@2026-11-26T17:19:33Z`
- PR: https://github.com/Homebrew/brew/pull/24795 · removed 2026-11-26T17:19:33Z by github-merge-queue · admitted 2026-11-26T17:08:35Z · group head `d9eda826c27b` · base `754c63222927`
- PR files (2): `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`
- head at attempt `e5999b802667` (merge-group commit parent); t_ci 2026-11-26T03:11:49Z (fallback: PR creation); head at next event `-`; next event {'at': '2026-11-26T17:52:08Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-26T17:52:08Z head `e5999b8026` → failed_checks; 2026-11-26T18:53:45Z head `1b1e0f5afe` → merged
- final: MERGED head `1b1e0f5afe45` merged 2026-11-26T19:06:45Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/dev-cmd/tests_spec.rb`, `opt/homebrew/Library/Homebrew/test/spec_helper.rb`, `opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb`, `private/tmp/homebrew-tests-20261126-3265-qwo72f/temp/d20261126-3265-d65hky/dependency_spec.rb`, `test/cask/lifecycle_temp_spec.rb`
- base delta to merge commit: 8 files
#### Failing jobs
- **CI / tests (macOS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/45865186865/job/140066083616
  - annotation failure `.github`:251 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/dev-cmd/tests_spec.rb`:279 Homebrew::DevCmd::Tests#ensure_test_dependency! skips when a dependency is missing under `brew test-bot`

Failure/Error: expect(status.exitstatus).to eq(0), output

  /opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class 
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-fad6987ca1375c39247f43b5440bed4422f651df4c1524e116e4ebb410ca10b1
Received 0 of 44782178 (0.0%), 0.0 MBs/sec
Received 44782178 of 44782178 (100.0%), 23.8 MBs/sec
Cache Size: ~43 MB (44782178 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/187c2fbb-f1c3-4c1d-a911-5850a4056100/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-macos-2-of-2-parallel-runtime-45848707960-1
Received 6648 of 6648 (100.0%), 0.0 MBs/sec
Cache Size: ~0 MB (6648 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/965e4fe4-e06e-46fd-b181-7ebe4e105f34/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 12955
........F
##[error]Homebrew::DevCmd::Tests#ensure_test_dependency! skips when a dependency is missing under `brew test-bot`

Failure/Error: expect(status.exitstatus).to eq(0), output

  /opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class has duplicated range: /[\s\p{Z}]+/
...

    1) missing dependency skips
       Failure/Error: Kernel.system("/bin/cp", "-cnp", package_path, *sidecars, target_api_internal_cache, exception: true)

       RuntimeError:
         Command failed with exit 1: /bin/cp
       # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'Kernel.system'
       # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'block (2 levels) in <top (required)>'
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::DevCmd::Tests#ensure_test_dependency! skips when a dependency is missing under `brew test-bot`
     Failure/Error: expect(status.exitstatus).to eq(0), output

       /opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class has duplicated range: /[\s\p{Z}]+/
...

         1) missing dependency skips
            Failure/Error: Kernel.system("/bin/cp", "-cnp", package_path, *sidecars, target_api_internal_cache, exception: true)

            RuntimeError:
              Command failed with exit 1: /bin/cp
            # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'Kernel.system'
            # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'block (2 levels) in <top (required)>'
...
       1 example, 1 failure

       Failed examples:

       rspec /private/tmp/homebrew-tests-20261126-3265-qwo72f/temp/d20261126-3265-d65hky/dependency_spec.rb:2 # missing dependency skips
...
  Cask::Installer retains backups when installation and restoration fail
    18.31 seconds ./test/cask/lifecycle_temp_spec.rb:111
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    18.24 seconds ./test/cask/lifecycle_temp_spec.rb:119
  Cask::Installer fails and retains temporary storage when an expected backup disappears
    14.86 seconds ./test/cask/lifecycle_temp_spec.rb:119

...
Line Coverage: 68.18% (55280 / 81084)
Branch Coverage: 44.8% (15019 / 33528)
Tests Failed

2 examples, 2 failures, 11 levels, 44 seconds

Took 540 seconds (9:00)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24811 (unrelated files): CI | tests (macOS, 2/2) | Run brew tests, #24803: CI | tests (macOS, 2/2) | Run brew tests
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-26T17:52:08Z head ``; removed 2026-11-26T18:03:48Z failed_checks; added 2026-11-26T18:53:45Z head `1b1e0f5afe`; removed 2026-11-26T19:06:44Z merged; merged 2026-11-26T19:06:45Z
#### Comments (removal → next admission or +7 d)
- 2026-11-26T17:39:49Z **MikeMcQuaid** (MEMBER): Makes sense!
#### Base since merge base (compare head…group base): ahead_by 12, 51 files
artefact matches in base files: `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`
#### Candidate partners (6: landed in (t_ci, group creation] + in flight ahead)
- #24791 [landed] 2026-11-26T15:08:55Z Merge pull request #24791 from Homebrew/test_speed_up — **matches: `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`**
- #24799 [landed] 2026-11-26T06:39:51Z Merge pull request #24799 from Homebrew/clear-tap-git-head-cache — 2 files, no match
- #24780 [landed] 2026-11-26T11:54:47Z Merge pull request #24780 from Homebrew/fix-cask-upgrade-backup — 10 files, no match
- #24786 [landed] 2026-11-26T12:28:46Z Merge pull request #24786 from Homebrew/refresh-self-updated-casks — 11 files, no match
- #24779 [landed] 2026-11-26T12:29:22Z Merge pull request #24779 from Homebrew/style-symlinked-tap-checkout — 4 files, no match
- #24789 [landed] 2026-11-26T12:29:48Z Merge pull request #24789 from Homebrew/check-vulnerability-fix-commits — 8 files, no match

### 360. `Homebrew/brew#24795@2026-11-26T18:03:48Z`
- PR: https://github.com/Homebrew/brew/pull/24795 · removed 2026-11-26T18:03:48Z by github-merge-queue · admitted 2026-11-26T17:52:08Z · group head `86bad17f5f3e` · base `373a2b9e9f90`
- PR files (2): `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`
- head at attempt `e5999b802667` (merge-group commit parent); t_ci 2026-11-26T03:11:49Z (fallback: PR creation); head at next event `1b1e0f5afe45`; next event {'at': '2026-11-26T18:53:45Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-26T18:53:45Z head `1b1e0f5afe` → merged
- final: MERGED head `1b1e0f5afe45` merged 2026-11-26T19:06:45Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh`, `opt/homebrew/Library/Homebrew/test/dev-cmd/tests_spec.rb`, `opt/homebrew/Library/Homebrew/test/spec_helper.rb`, `opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb`, `private/tmp/homebrew-tests-20261126-3066-6xcljk/temp/d20261126-3066-bpkanf/dependency_spec.rb`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (macOS, 2/2)** [failure, attempt 1] failed steps ['Run brew tests'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/45871335141/job/140087220603
  - annotation failure `.github`:245 Process completed with exit code 1.
  - annotation failure `/opt/homebrew/Library/Homebrew/test/dev-cmd/tests_spec.rb`:279 Homebrew::DevCmd::Tests#ensure_test_dependency! skips when a dependency is missing under `brew test-bot`

Failure/Error: expect(status.exitstatus).to eq(0), output

  /opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class 
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
##[endgroup]
Cache hit for: macos-26-tests-rubygems-fad6987ca1375c39247f43b5440bed4422f651df4c1524e116e4ebb410ca10b1
Received 0 of 44782178 (0.0%), 0.0 MBs/sec
Received 44782178 of 44782178 (100.0%), 22.8 MBs/sec
Cache Size: ~43 MB (44782178 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/020f058b-92fe-4d7c-93b5-a441cecd1929/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
##[endgroup]
Cache hit for restore-key: tests-macos-2-of-2-parallel-runtime-45848707960-1
Received 6648 of 6648 (100.0%), 0.0 MBs/sec
Cache Size: ~0 MB (6648 B)
[command]/opt/homebrew/bin/gtar -xf /Users/runner/work/_temp/3731a17c-be4c-41d1-a8fb-11c0b78d1d16/cache.tzst -P -C /Users/runner/work/brew/brew --delay-directory-restore --use-compress-program unzstd
...
Randomized with seed 34023
................................................................................................................................................................................................................................................................................................................................................................................................................
##[error]Homebrew::DevCmd::Tests#ensure_test_dependency! skips when a dependency is missing under `brew test-bot`

Failure/Error: expect(status.exitstatus).to eq(0), output

  /opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class has duplicated range: /[\s\p{Z}]+/
...

    1) missing dependency skips
       Failure/Error: Kernel.system("/bin/cp", "-cnp", package_path, *sidecars, target_api_internal_cache, exception: true)

       RuntimeError:
         Command failed with exit 1: /bin/cp
       # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'Kernel.system'
       # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'block (2 levels) in <top (required)>'
...
................................................................................................................................................................................................................................................................................................................................................................................................................

Failures:

  1) Homebrew::DevCmd::Tests#ensure_test_dependency! skips when a dependency is missing under `brew test-bot`
     Failure/Error: expect(status.exitstatus).to eq(0), output

       /opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class has duplicated range: /[\s\p{Z}]+/
...

         1) missing dependency skips
            Failure/Error: Kernel.system("/bin/cp", "-cnp", package_path, *sidecars, target_api_internal_cache, exception: true)

            RuntimeError:
              Command failed with exit 1: /bin/cp
            # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'Kernel.system'
            # /opt/homebrew/Library/Homebrew/test/spec_helper.rb:383:in 'block (2 levels) in <top (required)>'
...
       1 example, 1 failure

       Failed examples:

       rspec /private/tmp/homebrew-tests-20261126-3066-6xcljk/temp/d20261126-3066-bpkanf/dependency_spec.rb:2 # missing dependency skips
...

/opt/homebrew/Library/Homebrew/vendor/bundle/ruby/4.0.0/gems/kramdown-2.5.2/lib/kramdown/parser/base.rb:60: warning: character class has duplicated range: /[\s\p{Z}]+/
Tests Failed

Randomized with seed 34023
...

Took 516 seconds (8:36)
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/bin/bash /Users/runner/work/_actions/Homebrew/actions/ceec4e8419bb3c97ce96e9dda7738499ed5f869d/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
#24811 (unrelated files): CI | tests (macOS, 2/2) | Run brew tests, #24803: CI | tests (macOS, 2/2) | Run brew tests
#### Follow-up commits (removal → next admission/merge)
- 2026-11-26T18:12:02Z commit `1b1e0f5afe` parents=1 Skip missing test tools under brew test-bot — files: `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`
- 2026-11-26T18:13:37Z force_push `1b1e0f5afe` parents=1 Skip missing test tools under brew test-bot — files: `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`
#### Later queue events
added 2026-11-26T18:53:45Z head `1b1e0f5afe`; removed 2026-11-26T19:06:44Z merged; merged 2026-11-26T19:06:45Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 20, 58 files
artefact matches in base files: `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`
#### Candidate partners (14: landed in (t_ci, group creation] + in flight ahead)
- #24791 [landed] 2026-11-26T15:08:55Z Merge pull request #24791 from Homebrew/test_speed_up — **matches: `Library/Homebrew/test/dev-cmd/tests_spec.rb`, `Library/Homebrew/test/spec_helper.rb`**
- #24798 [in_flight]   — 1 files, no match
- #24801 [in_flight]   — 1 files, no match
- #24794 [in_flight]   — 4 files, no match
- #24785 [in_flight]   — 2 files, no match
- #24799 [landed] 2026-11-26T06:39:51Z Merge pull request #24799 from Homebrew/clear-tap-git-head-cache — 2 files, no match
- #24780 [landed] 2026-11-26T11:54:47Z Merge pull request #24780 from Homebrew/fix-cask-upgrade-backup — 10 files, no match
- #24786 [landed] 2026-11-26T12:28:46Z Merge pull request #24786 from Homebrew/refresh-self-updated-casks — 11 files, no match
- #24779 [landed] 2026-11-26T12:29:22Z Merge pull request #24779 from Homebrew/style-symlinked-tap-checkout — 4 files, no match
- #24789 [landed] 2026-11-26T12:29:48Z Merge pull request #24789 from Homebrew/check-vulnerability-fix-commits — 8 files, no match
- #24785 [landed] 2026-11-26T17:40:15Z Merge pull request #24785 from Homebrew/cask-loader-receipt-formula-dependencies — 2 files, no match
- #24794 [landed] 2026-11-26T17:47:10Z Merge pull request #24794 from Homebrew/prepared-bump-checks — 4 files, no match
- #24801 [landed] 2026-11-26T17:50:29Z Merge pull request #24801 from Homebrew/dependency-expand-guard-specs — 1 files, no match
- #24798 [landed] 2026-11-26T17:51:05Z Merge pull request #24798 from Homebrew/remove-codecov-token — 1 files, no match

### 361. `Homebrew/brew#24832@2026-11-27T16:23:59Z`
- PR: https://github.com/Homebrew/brew/pull/24832 · removed 2026-11-27T16:23:59Z by github-merge-queue · admitted 2026-11-27T16:12:39Z · group head `0c51e8c5b4fd` · base `bd573ccb69a9`
- PR files (3): `Library/Homebrew/cask/utils/copy_xattrs.rb`, `Library/Homebrew/extend/os/mac/cask/quarantine.rb`, `Library/Homebrew/test/cask/quarantine_spec.rb`
- head at attempt `c09368ee6683` (merge-group commit parent); t_ci 2026-11-27T14:57:35Z; head at next event `c09368ee6683`; next event {'at': '2026-11-27T16:25:08Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-27T16:25:08Z head `c09368ee66` → merged
- final: MERGED head `c09368ee6683` merged 2026-11-27T16:37:59Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `actions/61b401267256bb9c047d6d1481b176d5772a0ba7/setup-homebrew/post.sh`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / tests (online, 2/2)** [failure, attempt 1] failed steps ['Install Linux test shells'] · log HTTP 200 · https://github.com/Homebrew/brew/actions/runs/46031680040/job/140616797362
  - annotation failure `.github`:38 Process completed with exit code 100.
  - annotation warning `.github`:46 Landlock ABI 10 or later is required to deny all network access; found ABI 8. Applying the network restrictions supported by this kernel.
```text
##[endgroup]
Cache hit for: ubuntu-latest-tests-rubygems-609caba18d7a91a327d5a3537297dbadf4b86a53498e16e2bddedaccb09ec798
Received 40935940 of 40935940 (100.0%), 62.4 MBs/sec
Cache Size: ~39 MB (40935940 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/b209af99-b7a6-47c8-850f-fdc36e56946f/cache.tzst -P -C /home/runner/work/brew/brew --use-compress-program unzstd
...
Get:18 http://us-east-1.ec2.archive.ubuntu.com/ubuntu resolute-security/restricted Translation-en [128 kB]
Reading package lists...
E: Failed to fetch https://packages.microsoft.com/ubuntu/26.04/prod/dists/resolute/InRelease  403  Forbidden [IP: 13.107.246.40 443]
E: The repository 'https://packages.microsoft.com/ubuntu/26.04/prod resolute InRelease' is no longer signed.
##[error]Process completed with exit code 100.
Post job cleanup.
[command]/bin/bash /home/runner/work/_actions/Homebrew/actions/61b401267256bb9c047d6d1481b176d5772a0ba7/setup-homebrew/post.sh false
```
#### Own CI on the attempted head (check runs)
Analyze=success, Build runner Docker image (linux/amd64)=success, Build runner Docker image (linux/arm64)=success, No brew ruby=success, Open/close deploy issue=skipped, Publish multi-platform runner Docker image=skipped, analytics (Linux)=success, analytics (macOS)=success, bundle and services (Linux)=success, bundle and services (macOS)=success, cask audit (Linux)=success, cask audit (macOS)=success, check-commit-format=success, deploy=skipped, docker (arm64 Ubuntu 24.04)=success, docker (arm64 Ubuntu 26.04)=success, docker (x86_64 Ubuntu 24.04)=success, docker (x86_64 Ubuntu 26.04)=success, docs=success, formula audit=success, generate-tags=success, manage=success, merge=skipped, syntax=success, tap syntax=success, test-bot (Linux Homebrew glibc)=success, test-bot (Linux arm64)=success, test-bot (Linux arm64, padded prefix)=success, test-bot (Linux containerless)=success, test-bot (Linux x86_64)=success, test-bot (Linux x86_64, padded prefix)=success, test-bot (macOS arm64)=success, test-bot (macOS arm64, padded prefix)=success, test-bot (no Sorbet)=success, tests (Linux, 1/2)=success, tests (Linux, 2/2)=success, tests (generic OS, 1/2)=success, tests (generic OS, 2/2)=success, tests (load-only Linux)=success, tests (load-only macOS)=success, tests (macOS, 1/2)=success, tests (macOS, 2/2)=success, tests (no Sorbet)=success, tests (online, 1/2)=success, tests (online, 2/2)=success, update-test (Linux)=success, update-test (macOS)=success, upload_sarif=success, vendored gems=success, workflow_syntax=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-27T16:25:08Z head `c09368ee66`; removed 2026-11-27T16:37:58Z merged; merged 2026-11-27T16:37:59Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 10 files
artefact matches in base files: none
#### Candidate partners (6: landed in (t_ci, group creation] + in flight ahead)
- #24831 [in_flight]   — 1 files, no match
- #24833 [in_flight]   — 2 files, no match
- #24834 [in_flight]   — 3 files, no match
- #24834 [landed] 2026-11-27T16:04:21Z Merge pull request #24834 from Homebrew/rubocop-class_inheritance — 3 files, no match
- #24833 [landed] 2026-11-27T16:04:23Z Merge pull request #24833 from Homebrew/list-official-items-once — 2 files, no match
- #24831 [landed] 2026-11-27T16:11:22Z Merge pull request #24831 from Homebrew/attestation-distribution-contract — 1 files, no match

