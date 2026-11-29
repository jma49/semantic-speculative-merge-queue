# microsoft/TypeScript: annotation packet

Evidence only; no pre-labels.

### 1. `microsoft/TypeScript#64099@2026-09-01T17:56:14Z`
- PR: https://github.com/microsoft/TypeScript/pull/64099 · removed 2026-09-01T17:56:14Z by github-merge-queue · admitted 2026-09-01T17:46:05Z · group head `92a4d028639a` · base `253c5e2074a4`
- PR files (4): `tsc/internal/checker/checker.go`, `tsc/internal/checker/grammarchecks.go`, `tsc/testdata/baselines/reference/conformance/importAttributes12.errors.txt`, `tsc/testdata/tests/cases/conformance/importAttributes/importAttributes12.ts`
- head at attempt `30d5a2dc2f99` (timeline proxy (squash queue; committedDate)); t_ci 2026-08-30T17:06:18Z; head at next event `ab2d10045911`; next event {'at': '2026-09-02T11:08:25Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-02T11:08:25Z head `ab2d100459` → merged
- final: MERGED head `ab2d10045911` merged 2026-09-02T11:19:03Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `+importAttributes12.ts`, `TestLocal/importAttributes12.ts`, `baseline.go`, `importAttributes12.ts`, `testdata/baselines/reference/conformance/importAttributes12.errors.txt`, `tsc/testdata/baselines/reference/conformance/importAttributes12.errors.txt`
- base delta to merge commit: 45 files
#### Failing jobs
- **CI / go-test** [failure, attempt 1] failed steps ['Tests without Node.js'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/33539726989/job/99962702633
  - annotation failure `.github`:133 Process completed with exit code 1.
```text
ok  	github.com/microsoft/TypeScript/tsc/internal/stringutil	0.030s
ok  	github.com/microsoft/TypeScript/tsc/internal/symlinks	0.019s
--- FAIL: TestLocal (2.26s)
    --- FAIL: TestLocal/importAttributes12.ts (0.00s)
        --- FAIL: TestLocal/importAttributes12.ts/error (0.00s)
            baseline.go:79: the baseline file /home/runner/work/_temp/tsc/testdata/baselines/reference/conformance/importAttributes12.errors.txt has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
FAIL
FAIL	github.com/microsoft/TypeScript/tsc/internal/testrunner	133.155s
?   	github.com/microsoft/TypeScript/tsc/internal/testutil	[no test files]
?   	github.com/microsoft/TypeScript/tsc/internal/testutil/autoimporttestutil	[no test files]
...
ok  	github.com/microsoft/TypeScript/tsc/internal/vfs/vfstest	0.102s
?   	github.com/microsoft/TypeScript/tsc/internal/vfs/wrapvfs	[no test files]
FAIL
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Run actions/setup-go@b7ad1dad31e06c5925ef5d2fc7ad053ef454303e;id=__21541628-ae68-4ff9-9c95-966737a8c079.__actions_setup-go]
```
- **CI / test (ubuntu-latest)** [failure, attempt 1] failed steps ['Tests', 'Print baseline diff on failure'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/33539726989/job/99962702699
  - annotation failure `.github`:53 Process completed with exit code 1.
  - annotation failure `.github`:28 Import attribute values must be stri
  - annotation failure `.github`:21 Type '{ "resolution-mode": 0; }' is not assignable to type 'ImportAttributes'.
  - annotation failure `.github`:102 Process completed with exit code 1.
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-c3b31fb0d0c8b367ac65bc9b53ec9aedb6521142ac844f80cdf9ea380241706c
Received 78076522 of 78076522 (100.0%), 99.0 MBs/sec
Cache Size: ~74 MB (78076522 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/986ec587-e815-4000-8efd-d426f4a24a1d/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✖  internal/testrunner (1m58.533s)

=== Failed
=== FAIL: internal/testrunner TestLocal/importAttributes12.ts/error (0.00s)
    baseline.go:79: the baseline file /home/runner/work/TypeScript/TypeScript/tsc/testdata/baselines/reference/conformance/importAttributes12.errors.txt has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
...

DONE 161724 tests, 2553 skipped, 3 failures in 253.979s
[17:55:39.067] [0] ✘ Command failed with exit code 1: gotestsum --format-hide-empty-pkg --hide-summary skipped -- ./... '--timeout=45m'
[17:55:39.067] [0] ✘ (done in 8m 22.8s)
Error in test:tsc in 8m 22.8s
ExecaError: Command failed with exit code 1: gotestsum --format-hide-empty-pkg --hide-summary skipped -- ./... '--timeout=45m'
Completed test:tsc with errors in 8m 22.8s
Failed tasks: test:tsc
##[error]Process completed with exit code 1.
##[group]Run npx hereby baseline-accept
npx hereby baseline-accept
...
 importAttributes12.ts(10,12): error TS2858: Import attribute values must be string literal expressions.
 importAttributes12.ts(16,28): error TS2858: Import attribute values must be string literal expressions.
##[error]+importAttributes12.ts(21,11): error TS2322: Type '{ "resolution-mode": 0; }' is not assignable to type 'ImportAttributes'.
+  Property 'resolution-mode' is incompatible with index signature.
+    Type 'number' is not assignable to type 'string'.
...
         export interface Type {}
     }
##[error]@@ -30,10 +33,16 @@ importAttributes12.ts(28,28): error TS2858: Import attribute values must be stri
     
     type T5 = import("dependency", {
...
     
     type T6 = import("dependency", {
##[error]Process completed with exit code 1.
##[group]Run actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a
with:
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/33539726989/job/99965784793
  - annotation failure `.github`:68 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64026 (unrelated files): CI | required | Check required jobs
#### Follow-up commits (removal → next admission/merge)
- 2026-09-01T18:25:27Z commit `1bb07e63f8` parents=2 Merge branch 'main' into fix/62179 — files: `.github/workflows/accept-baselines-fix-lints.yaml`, `.github/workflows/close-issues.yml`, `.github/workflows/codeql.yml`, `.github/workflows/create-cherry-pick-pr.yml`, `.github/workflows/scorecard.yml`, `.github/workflows/sync-wiki.yml`, `packages/typescript/src/api/async/api.ts`, `packages/typescript/src/api/async/types.ts`, `packages/typescript/src/api/node/protocol.generated.ts`, `packages/typescript/src/api/proto.generated.ts`, `packages/typescript/src/api/sync/api.ts`, `packages/typescript/src/api/sync/types.ts`, `packages/typescript/src/ast/ast.generated.ts`, `packages/typescript/src/ast/factory.generated.ts`, `packages/typescript/src/ast/utils.ts` …
- 2026-09-01T19:18:27Z commit `dd7a674bca` parents=1 update baseline — files: `tsc/testdata/baselines/reference/conformance/importAttributes12.errors.txt`
- 2026-09-01T19:27:26Z commit `43d9d23698` parents=2 Merge branch 'main' into fix/62179 — files: `tsc/internal/execute/incremental/affectedfileshandler.go`, `tsc/internal/execute/tsctests/tsc_test.go`, `tsc/testdata/baselines/reference/tsc/incremental/json-module-diagnostics-are-cleared-after-fixing-the-json-file.js`
- 2026-09-02T07:27:48Z commit `ab2d100459` parents=2 Merge branch 'main' into fix/62179 — files: `.dprint.jsonc`, `.github/workflows/ci.yml`, `Herebyfile.mjs`, `package-lock.json`, `package.json`, `packages/typescript/package.json`, `packages/typescript/scripts/generateSync.ts`, `packages/typescript/src/api/async/api.ts`, `packages/typescript/src/api/async/client.ts`, `packages/typescript/src/api/node/encoder.ts`, `packages/typescript/src/api/node/node.infrastructure.ts`, `packages/typescript/src/api/node/wtf8.ts`, `packages/typescript/src/api/sync/api.ts`, `packages/typescript/test/async/api.bench.ts`, `packages/typescript/test/async/api.test.ts` …
#### Later queue events
added 2026-09-02T11:08:25Z head `ab2d100459`; removed 2026-09-02T11:19:02Z merged; merged 2026-09-02T11:19:03Z
#### Comments (removal → next admission or +7 d)
- 2026-09-01T18:17:43Z **jakebailey** (MEMBER): Seems like this needs a merge from main.
#### Base since merge base (compare head…group base): ahead_by 4, 211 files
artefact matches in base files: none
#### Candidate partners (4: landed in (t_ci, group creation] + in flight ahead)
- #64107 [landed] 2026-08-31T16:53:28Z Fix auto-import barrel ranking for path-prefix collisions (#64107) — 2 files, no match
- #64104 [landed] 2026-08-31T21:03:11Z Bump the github-actions group with 4 updates (#64104) — 6 files, no match
- #64109 [landed] 2026-08-31T23:15:54Z Expose labeled tuple element declarations in the TypeScript 7 API (#64109) — 9 files, no match
- #63931 [landed] 2026-08-31T23:53:18Z Support import attributes on ambient modules (#63931) — 197 files, no match

### 2. `microsoft/TypeScript#64026@2026-09-01T19:07:23Z`
- PR: https://github.com/microsoft/TypeScript/pull/64026 · removed 2026-09-01T19:07:23Z by github-merge-queue · admitted 2026-09-01T18:56:11Z · group head `875cddd66ce0` · base `473bcd20850b`
- PR files (3): `tsc/internal/execute/incremental/affectedfileshandler.go`, `tsc/internal/execute/tsctests/tsc_test.go`, `tsc/testdata/baselines/reference/tsc/incremental/json-module-diagnostics-are-cleared-after-fixing-the-json-file.js`
- head at attempt `6d0d279e0948` (timeline proxy (squash queue; committedDate)); t_ci 2026-08-26T23:23:11Z; head at next event `6d0d279e0948`; next event {'at': '2026-09-01T19:09:44Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-01T19:09:44Z head `6d0d279e09` → merged
- final: MERGED head `6d0d279e0948` merged 2026-09-01T19:20:39Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / package-feed-proxy** [failure, attempt 1] failed steps ['Run npm ci --registry=https://packagefeedproxy.microsoft.io/npm/'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/33546593514/job/99985505018
  - annotation failure `.github`:16 Process completed with exit code 152.
```text
npm warn deprecated whatwg-encoding@3.1.1: Use @exodus/bytes instead for a more spec-conformant and faster implementation
npm warn deprecated prebuild-install@7.1.3: No longer maintained. Please contact the author of the relevant native addon; alternatives are available.
npm error code ECONNRESET
npm error syscall read
npm error errno -104
npm error network read ECONNRESET
npm error network This is a problem related to network connectivity.
npm error network In most cases you are behind a proxy or have bad network settings.
...
npm error network If you are behind a proxy, please make sure that the 'proxy' config is set properly.  See: 'npm help config'
npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-09-01T18_57_00_605Z-debug-0.log
##[error]Process completed with exit code 152.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/33546593514/job/99988857841
  - annotation failure `.github`:64 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, build=success, extension=success, extension=success, format=success, format=success, generate=success, generate=success, lint (noembed)=failure, lint (noembed)=success, lint (ubuntu-latest)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, lint (windows-latest)=success, misc=success, misc=success, package-feed-proxy=success, package-feed-proxy=success, release-build=success, release-build=success, required=failure, required=success, smoke=success, smoke=success, test (concurrent test programs)=success, test (concurrent test programs)=success, test (noembed)=success, test (noembed)=success, test (race mode)=success, test (race mode)=success, test (ubuntu-latest)=success, test (ubuntu-latest)=success, test (windows-latest)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, test extra (windows-latest)=success, tidy=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64099 (unrelated files): CI | required | Check required jobs
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-01T19:09:44Z head `6d0d279e09`; merged 2026-09-01T19:20:39Z; removed 2026-09-01T19:20:39Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 27, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (22: landed in (t_ci, group creation] + in flight ahead)
- #63951 [landed] 2026-08-26T23:38:37Z Use ".ts" suffixed code action kinds (#63951) — 69 files, no match
- #63943 [landed] 2026-08-27T15:04:19Z [api] Add `.isReadonlySymbol()` method (#63943) — 8 files, no match
- #64045 [landed] 2026-08-27T15:59:32Z Delete pr_owners.txt (#64045) — 1 files, no match
- #64048 [landed] 2026-08-27T15:59:34Z Delete defunct GHA workflows (#64048) — 3 files, no match
- #63956 [landed] 2026-08-27T18:13:58Z [api] Add `.getNonMissingTypeOfSymbol()` method (#63956) — 8 files, no match
- #64032 [landed] 2026-08-27T19:08:43Z Fix accessing name on jsdoc link for invalid names (#64032) — 3 files, no match
- #64023 [landed] 2026-08-27T20:14:35Z Additional generator-based sync API methods (#64023) — 11 files, no match
- #64042 [landed] 2026-08-27T22:52:47Z Content mapper auto import formatting panic (#64042) — 11 files, no match
- #64081 [landed] 2026-08-28T19:23:58Z Make tsconfig move lifetime test deterministic (#64081) — 1 files, no match
- #64079 [landed] 2026-08-28T19:42:04Z Validate DocumentIdentifier arguments in API (#64079) — 5 files, no match
- #64078 [landed] 2026-08-28T19:42:50Z Complete the CompilerOptions API surface (#64078) — 5 files, no match
- #63950 [landed] 2026-08-28T19:43:02Z Add `createProgram` to API (#63950) — 24 files, no match
- #64080 [landed] 2026-08-28T19:46:12Z [api] Fix crash accessing tuple type reference data (#64080) — 11 files, no match
- #63996 [landed] 2026-08-28T20:25:33Z Fix scanning issues related to Unicode escapes in RegExp group names and refactor identifier scanning (#63996) — 48 files, no match
- #64083 [landed] 2026-08-28T23:02:07Z Fix SymbolFlags.All value by parsing operator precedence when generating TS enums from Go enums (#64083) — 6 files, no match
- #64082 [landed] 2026-08-28T23:02:16Z Verify `go test` works without node installed (#64082) — 2 files, no match
- #64107 [landed] 2026-08-31T16:53:28Z Fix auto-import barrel ranking for path-prefix collisions (#64107) — 2 files, no match
- #64104 [landed] 2026-08-31T21:03:11Z Bump the github-actions group with 4 updates (#64104) — 6 files, no match
- #64109 [landed] 2026-08-31T23:15:54Z Expose labeled tuple element declarations in the TypeScript 7 API (#64109) — 9 files, no match
- #63931 [landed] 2026-08-31T23:53:18Z Support import attributes on ambient modules (#63931) — 197 files, no match
- #64112 [landed] 2026-09-01T18:02:27Z Fix mapped type hover nil dereference (#64112) — 3 files, no match
- #64123 [landed] 2026-09-01T18:04:39Z Keep instantiation expression symbols distinct and stable (#64123) — 6 files, no match

### 3. `microsoft/TypeScript#64161@2026-09-08T18:37:06Z`
- PR: https://github.com/microsoft/TypeScript/pull/64161 · removed 2026-09-08T18:37:06Z by github-merge-queue · admitted 2026-09-08T18:25:29Z · group head `841cc0753653` · base `1f70213d4922`
- PR files (2): `.github/copilot-instructions.md`, `Herebyfile.mjs`
- head at attempt `24e4d3277cd3` (timeline proxy (squash queue; committedDate)); t_ci 2026-09-08T17:53:51Z; head at next event `24e4d3277cd3`; next event {'at': '2026-09-08T18:42:21Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-08T18:42:21Z head `24e4d3277c` → merged
- final: MERGED head `24e4d3277cd3` merged 2026-09-08T18:53:40Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `.golangci.yml`, `cmd/machotool/main.go`, `tools/cmd/machotool/main.go`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / lint (ubuntu-latest)** [failure, attempt 1] failed steps ['Run npx hereby lint'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/34262977028/job/102185275447
  - annotation failure `.github`:236 Process completed with exit code 1.
  - annotation failure `.github`:18 github.com/blacktop/go-macho@v1.1.263: read "https://proxy.golang.org/github.com/blacktop/go-macho/@v/v1.1.263.zip": stream error: stream ID 1; INTERNAL_ERROR; received from peer) (typecheck)
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-782322b6e6c682c2ce8a93be8b962961810348a6b9ab0850c65facbf24a452e7
Received 79006509 of 79006509 (100.0%), 168.9 MBs/sec
Cache Size: ~75 MB (79006509 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/f7b47dcc-be38-4620-af57-b2e07b346ba9/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
Linting tools
$ /home/runner/work/TypeScript/TypeScript/tools/custom-gcl run --config ../.golangci.yml
##[error]tools/cmd/machotool/main.go:18:16: could not import github.com/blacktop/go-macho (cmd/machotool/main.go:18:2: github.com/blacktop/go-macho@v1.1.263: read "https://proxy.golang.org/github.com/blacktop/go-macho/@v/v1.1.263.zip": stream error: stream ID 1; INTERNAL_ERROR; received from peer) (typecheck)
Error in lint in 8m 33.9s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/custom-gcl run --config ../.golangci.yml` exited with a non-zero status (1)
	blacktopmacho "github.com/blacktop/go-macho"
	              ^
...
* typecheck: 1
Completed lint with errors in 8m 33.9s
Failed tasks: lint
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Run actions/setup-go@b7ad1dad31e06c5925ef5d2fc7ad053ef454303e;id=__14b809d0-cf1c-4339-a19d-89377d38c020.__actions_setup-go]
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/34262977028/job/102188858618
  - annotation failure `.github`:64 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64178 (unrelated files): CI | required | Check required jobs, #64190 (unrelated files): CI | required | Check required jobs
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-08T18:42:21Z head `24e4d3277c`; merged 2026-09-08T18:53:40Z; removed 2026-09-08T18:53:40Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 9, 47 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 4. `microsoft/TypeScript#64178@2026-09-09T15:21:59Z`
- PR: https://github.com/microsoft/TypeScript/pull/64178 · removed 2026-09-09T15:21:59Z by github-merge-queue · admitted 2026-09-09T15:10:27Z · group head `b4814e394c2f` · base `6ef3b2ce767e`
- PR files (9): `tsc/internal/api/session.go`, `tsc/internal/api/session_completion_test.go`, `tsc/internal/ls/autoimport/fix.go`, `tsc/internal/ls/autoimport/import_adder.go`, `tsc/internal/ls/autoimport/view.go`, `tsc/internal/ls/codeactions_fixclassincorrectlyimplementsinterface.go`, `tsc/internal/ls/codeactions_importfixes.go`, `tsc/internal/ls/completions.go`, `tsc/internal/ls/languageservice.go`
- head at attempt `61ecaadbfc94` (timeline proxy (squash queue; committedDate)); t_ci 2026-09-09T06:27:54Z; head at next event `61ecaadbfc94`; next event {'at': '2026-09-09T15:51:21Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-09T15:51:21Z head `61ecaadbfc` → merged
- final: MERGED head `61ecaadbfc94` merged 2026-09-09T16:03:08Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 6 files
#### Failing jobs
- **CI / tidy** [failure, attempt 1] failed steps ['Run go -C ./tools mod tidy -diff'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/34368523449/job/102523424612
  - annotation failure `.github`:41 Process completed with exit code 1.
```text
	github.com/anchore/quill/quill/pki/load imports
	software.sslmate.com/src/go-pkcs12 imports
	golang.org/x/crypto/pbkdf2: golang.org/x/crypto@v0.53.0: read "https://proxy.golang.org/golang.org/x/crypto/@v/v0.53.0.zip": stream error: stream ID 109; INTERNAL_ERROR; received from peer
go: github.com/microsoft/TypeScript/tools/cmd/machotool imports
	github.com/anchore/quill/quill/sign imports
...
	github.com/github/smimesign/ietf-cms/protocol tested by
	github.com/github/smimesign/ietf-cms/protocol.test imports
	golang.org/x/crypto/pkcs12: golang.org/x/crypto@v0.53.0: read "https://proxy.golang.org/golang.org/x/crypto/@v/v0.53.0.zip": stream error: stream ID 109; INTERNAL_ERROR; received from peer
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Run actions/setup-go@b7ad1dad31e06c5925ef5d2fc7ad053ef454303e;id=__d0011971-3ff1-4de3-abcf-2ba330aa56e8.__actions_setup-go]
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/34368523449/job/102527461716
  - annotation failure `.github`:64 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64161 (unrelated files): CI | required | Check required jobs
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-09T15:51:21Z head `61ecaadbfc`; removed 2026-09-09T16:03:07Z merged; merged 2026-09-09T16:03:08Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 1, 1 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #64201 [landed] 2026-09-09T14:50:26Z Restack skill (#64201) — 1 files, no match
- #64190 [landed] 2026-09-09T15:10:32Z [api] Add `GenericType` type (#64190) — 6 files, no match

### 5. `microsoft/TypeScript#64646@2026-10-05T20:50:01Z`
- PR: https://github.com/microsoft/TypeScript/pull/64646 · removed 2026-10-05T20:50:01Z by github-merge-queue · admitted 2026-10-05T19:52:14Z · group head `70e6496a3240` · base `ca197b7b8586`
- PR files (16): `tsc/internal/checker/checker.go`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=false).errors.txt`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=false).js`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=false).symbols`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=false).types`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=true).errors.txt`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=true).js`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=true).symbols`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=false,strictnullchecks=true).types`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=true,strictnullchecks=false).errors.txt`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=true,strictnullchecks=false).symbols`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=true,strictnullchecks=false).types`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=true,strictnullchecks=true).errors.txt`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=true,strictnullchecks=true).symbols`, `tsc/testdata/baselines/reference/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined(noemit=true,strictnullchecks=true).types`, `tsc/testdata/tests/cases/compiler/flakyDiagnosticsJsClassPropertyInitializedToUndefined.ts`
- head at attempt `1d50de295153` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-05T16:44:39Z; head at next event `1d50de295153`; next event {'at': '2026-10-06T00:07:13Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-06T00:07:13Z head `1d50de2951` → merged
- final: MERGED head `1d50de295153` merged 2026-10-06T00:18:01Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / extension** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/microsoft/TypeScript/actions/runs/37366204233/job/111951886399
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / codegen** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/microsoft/TypeScript/actions/runs/37366204233/job/111951886667
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / build** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/microsoft/TypeScript/actions/runs/37366204233/job/111951886721
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / lint (ubuntu-latest)** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/microsoft/TypeScript/actions/runs/37366204233/job/111951886809
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / test (ubuntu-latest)** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/microsoft/TypeScript/actions/runs/37366204233/job/111951886838
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / test (noembed)** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/microsoft/TypeScript/actions/runs/37366204233/job/111951886865
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- … 5 more failing jobs: format, go-test, required, smoke, tidy
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-06T00:07:13Z head `1d50de2951`; removed 2026-10-06T00:18:00Z merged; merged 2026-10-06T00:18:01Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 19, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (3: landed in (t_ci, group creation] + in flight ahead)
- #64620 [landed] 2026-10-05T16:59:52Z Remove legacy localization handbacks (#64620) — 13 files, no match
- #64624 [landed] 2026-10-05T17:10:43Z Fix idle cache clean timer never being stored on Session (#64624) — 2 files, no match
- #64632 [landed] 2026-10-05T17:54:49Z Restart a file's imports when a later arrival lowers its node_modules depth (#64632) — 3 files, no match

### 6. `microsoft/TypeScript#64639@2026-10-09T17:09:19Z`
- PR: https://github.com/microsoft/TypeScript/pull/64639 · removed 2026-10-09T17:09:19Z by github-merge-queue · admitted 2026-10-09T16:54:08Z · group head `098f2df07e59` · base `6ad8c56f9b5a`
- PR files (2): `tsc/internal/ipc/conn_sync.go`, `tsc/internal/ipc/conn_sync_test.go`
- head at attempt `55d745a4ab23` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-07T07:47:57Z; head at next event `55d745a4ab23`; next event {'at': '2026-10-09T17:11:22Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-09T17:11:22Z head `55d745a4ab` → merged
- final: MERGED head `55d745a4ab23` merged 2026-10-09T17:23:14Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / package-feed-proxy** [failure, attempt 1] failed steps ['Run npm ci --registry=https://packagefeedproxy.microsoft.io/npm/'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/37962460772/job/113928468182
  - annotation failure `.github`:8 Process completed with exit code 1.
```text
##[endgroup]
npm error code E504
npm error 504 Gateway Time-out - GET https://packagefeedproxy.microsoft.io/npm/typescript/-/typescript-6.0.3.tgz
npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-10-09T16_55_25_835Z-debug-0.log
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/37962460772/job/113934254558
  - annotation failure `.github`:68 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-09T17:11:22Z head `55d745a4ab`; removed 2026-10-09T17:23:13Z merged; merged 2026-10-09T17:23:14Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 25, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (12: landed in (t_ci, group creation] + in flight ahead)
- #64651 [landed] 2026-10-07T17:25:01Z Fix crashes on malformed destructuring assignments during emit (#64651) — 26 files, no match
- #64675 [landed] 2026-10-07T18:41:18Z Try to filter go compiler test files before reading them and building compiler tests (#64675) — 3 files, no match
- #64647 [landed] 2026-10-07T19:28:28Z [api] Expose API client modules from VS Code extension (#64647) — 14 files, no match
- #64640 [landed] 2026-10-07T20:09:37Z fix(64627): reject deferred imports without namespace bindings (#64640) — 18 files, no match
- #64670 [landed] 2026-10-07T20:48:41Z fix(64665): fix emit crash for duplicate private names in decorated classes (#64670) — 8 files, no match
- #64676 [landed] 2026-10-07T21:07:33Z Fix CommonJS export assignments for shadowed names in function-local loops (#64676) — 5 files, no match
- #64642 [landed] 2026-10-07T22:00:26Z Fix `workspace/symbol` crash on an inferred project without a program (#64642) — 2 files, no match
- #64469 [landed] 2026-10-07T22:33:21Z Index re-exporting modules for declaration emit (#64469) — 6 files, no match
- #64674 [landed] 2026-10-07T23:11:24Z Make computed property names always checked, regardless of parent grammar errors (#64674) — 56 files, no match
- #64686 [landed] 2026-10-08T05:40:08Z Move the getDocumentationForSymbol docstring onto the function (#64686) — 1 files, no match
- #64681 [landed] 2026-10-08T15:21:24Z [api] Prepare for beta release (#64681) — 46 files, no match
- #64691 [landed] 2026-10-08T19:50:36Z Shared data symbols (#64691) — 65 files, no match

### 7. `microsoft/TypeScript#63971@2026-10-13T23:27:21Z`
- PR: https://github.com/microsoft/TypeScript/pull/63971 · removed 2026-10-13T23:27:21Z by github-merge-queue · admitted 2026-10-13T23:13:26Z · group head `b47521ba5ac9` · base `6656c1c12c90`
- PR files (6): `tsc/internal/transformers/tstransforms/runtimesyntax.go`, `tsc/testdata/baselines/reference/compiler/anonymousClassDeclarationWithClassDecorator.errors.txt`, `tsc/testdata/baselines/reference/compiler/anonymousClassDeclarationWithClassDecorator.js`, `tsc/testdata/baselines/reference/compiler/anonymousClassDeclarationWithClassDecorator.symbols`, `tsc/testdata/baselines/reference/compiler/anonymousClassDeclarationWithClassDecorator.types`, `tsc/testdata/tests/cases/compiler/anonymousClassDeclarationWithClassDecorator.ts`
- head at attempt `6a3799c1814a` (timeline proxy (squash queue; committedDate)); t_ci 2026-08-25T06:57:20Z; head at next event `6a3799c1814a`; next event {'at': '2026-10-13T23:28:23Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-13T23:28:23Z head `6a3799c181` → merged
- final: MERGED head `6a3799c1814a` merged 2026-10-13T23:39:30Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 134 files
#### Failing jobs
- **CI / misc** [failure, attempt 1] failed steps ['Run ./.github/actions/setup-go'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/38482929617/job/115589605741
  - annotation failure `.github`:31 Failed to download Go 1.27 for platform linux/x64 from https://aka.ms/golang/release/latest/go1.27.linux-amd64.tar.gz: Error: The process '/usr/bin/tar' failed with exit code 2
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-31e2ae8b597d54840f649b5a34c659dde3a2e5f672f294ade40dc16db0c6d836
Received 75721051 of 75721051 (100.0%), 191.0 MBs/sec
Cache Size: ~72 MB (75721051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/9b73855c-c25f-42a6-8a3a-6d1bf464fac4/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
/usr/bin/tar: Child returned status 1
/usr/bin/tar: Error is not recoverable: exiting now
##[error]Failed to download Go 1.27 for platform linux/x64 from https://aka.ms/golang/release/latest/go1.27.linux-amd64.tar.gz: Error: The process '/usr/bin/tar' failed with exit code 2
##[end-action id=__self.__actions_setup-go;outcome=failure;conclusion=failure;duration_ms=52797]
##[start-action display=Cache Go modules;id=__self.__actions_cache]
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/38482929617/job/115594080593
  - annotation failure `.github`:68 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, extension=success, format=success, generate=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-13T23:28:23Z head `6a3799c181`; removed 2026-10-13T23:39:29Z merged; merged 2026-10-13T23:39:30Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 281, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (258: landed in (t_ci, group creation] + in flight ahead)
- #63984 [landed] 2026-08-25T16:19:28Z Fix TS2454 false positive for closed-over mutable variables (#63984) — 5 files, no match
- #63992 [landed] 2026-08-25T17:02:35Z Update publish naming (#63992) — 2 files, no match
- #63991 [landed] 2026-08-25T17:09:56Z Update and pin GHA actions (#63991) — 5 files, no match
- #63994 [landed] 2026-08-25T17:32:50Z docs(readme): update blog link to devblogs and use relative CONTRIBUTING.md links (#63994) — files unknown
- #64015 [landed] 2026-08-25T19:58:45Z Fix content mapper flaky test (#64015) — 2 files, no match
- #64010 [landed] 2026-08-25T19:59:01Z Remove free-disk-space step from CI (#64010) — 1 files, no match
- #63891 [landed] 2026-08-25T20:12:29Z Fix link in comment (#63891) — 1 files, no match
- #63935 [landed] 2026-08-25T20:20:45Z  Port `formatDiagnostics` and `formatDiagnosticsWithColorAndContext` (#63935) — 13 files, no match
- #64009 [landed] 2026-08-25T20:24:46Z Don't depend on vfstest for transpile (#64009) — 5 files, no match
- #64016 [landed] 2026-08-25T21:09:16Z Disable concurrent test programs job in merge queue (#64016) — 1 files, no match
- #63937 [landed] 2026-08-25T21:17:03Z Add arbitrary API request batching (#63937) — 12 files, no match
- #63993 [landed] 2026-08-25T22:22:40Z Make bundled/lib the canonical lib file source (#63993) — 113 files, no match
- #64020 [landed] 2026-08-25T22:23:08Z Fix release pipeline (#64020) — 1 files, no match
- #64022 [landed] 2026-08-26T00:44:31Z Restore compiler benchmark fixture (#64022) — 88 files, no match
- #64024 [landed] 2026-08-26T01:29:30Z Fix transpileModule/transpileDeclaration bugs (#64024) — 13 files, no match
- #63957 [landed] 2026-08-26T14:39:51Z [api] Add `hasTrailingComma` getter in the `RemoteNodeList` class (#63957) — 9 files, no match
- #63998 [landed] 2026-08-26T14:40:42Z Reduce path-mapping cache memory usage for projects with many paths (#63998) — 2 files, no match
- #63945 [landed] 2026-08-26T18:54:17Z [api] Add `.getTargetSymbol()` method (#63945) — 9 files, no match
- #64039 [landed] 2026-08-26T22:21:55Z Fix infinite recursion bug involving `as const` assertions in loops (#64039) — 4 files, no match
- #64036 [landed] 2026-08-26T23:02:44Z Prevent LSP panics on stale document notifications (#64036) — 2 files, no match
- #63951 [landed] 2026-08-26T23:38:37Z Use ".ts" suffixed code action kinds (#63951) — 69 files, no match
- #63943 [landed] 2026-08-27T15:04:19Z [api] Add `.isReadonlySymbol()` method (#63943) — 8 files, no match
- #64045 [landed] 2026-08-27T15:59:32Z Delete pr_owners.txt (#64045) — 1 files, no match
- #64048 [landed] 2026-08-27T15:59:34Z Delete defunct GHA workflows (#64048) — 3 files, no match
- #63956 [landed] 2026-08-27T18:13:58Z [api] Add `.getNonMissingTypeOfSymbol()` method (#63956) — 8 files, no match
- #64032 [landed] 2026-08-27T19:08:43Z Fix accessing name on jsdoc link for invalid names (#64032) — 3 files, no match
- #64023 [landed] 2026-08-27T20:14:35Z Additional generator-based sync API methods (#64023) — 11 files, no match
- #64042 [landed] 2026-08-27T22:52:47Z Content mapper auto import formatting panic (#64042) — 11 files, no match
- #64081 [landed] 2026-08-28T19:23:58Z Make tsconfig move lifetime test deterministic (#64081) — 1 files, no match
- #64079 [landed] 2026-08-28T19:42:04Z Validate DocumentIdentifier arguments in API (#64079) — 5 files, no match
- #64078 [landed] 2026-08-28T19:42:50Z Complete the CompilerOptions API surface (#64078) — 5 files, no match
- #63950 [landed] 2026-08-28T19:43:02Z Add `createProgram` to API (#63950) — 24 files, no match
- #64080 [landed] 2026-08-28T19:46:12Z [api] Fix crash accessing tuple type reference data (#64080) — 11 files, no match
- #63996 [landed] 2026-08-28T20:25:33Z Fix scanning issues related to Unicode escapes in RegExp group names and refactor identifier scanning (#63996) — 48 files, no match
- #64083 [landed] 2026-08-28T23:02:07Z Fix SymbolFlags.All value by parsing operator precedence when generating TS enums from Go enums (#64083) — 6 files, no match
- #64082 [landed] 2026-08-28T23:02:16Z Verify `go test` works without node installed (#64082) — 2 files, no match
- #64107 [landed] 2026-08-31T16:53:28Z Fix auto-import barrel ranking for path-prefix collisions (#64107) — 2 files, no match
- #64104 [landed] 2026-08-31T21:03:11Z Bump the github-actions group with 4 updates (#64104) — 6 files, no match
- #64109 [landed] 2026-08-31T23:15:54Z Expose labeled tuple element declarations in the TypeScript 7 API (#64109) — 9 files, no match
- #63931 [landed] 2026-08-31T23:53:18Z Support import attributes on ambient modules (#63931) — 197 files, no match
- #64112 [landed] 2026-09-01T18:02:27Z Fix mapped type hover nil dereference (#64112) — 3 files, no match
- #64123 [landed] 2026-09-01T18:04:39Z Keep instantiation expression symbols distinct and stable (#64123) — 6 files, no match
- #64026 [landed] 2026-09-01T19:09:44Z Clear stale incremental diagnostics after JSON module changes (#64026) — 3 files, no match
- #64084 [landed] 2026-09-01T20:02:21Z Add diagnostic for private identifiers in destructuring patterns (#64084) — 8 files, no match
- #64054 [landed] 2026-09-01T20:38:41Z Bump and clean up deps, raise min local node version (#64054) — 18 files, no match
- #64117 [landed] 2026-09-02T04:52:11Z Make the API disposable (#64117) — 9 files, no match
- #64099 [landed] 2026-09-02T11:08:25Z fix(62179): report non-string-literal values in import type attributes (#64099) — 4 files, no match
- #64137 [landed] 2026-09-02T17:43:19Z Fix TestContentMapperOpenFileExcludedByConfigChange race (#64137) — 1 files, no match
- #64131 [landed] 2026-09-02T20:34:00Z Fixed `anyFunctionType` leak (#64131) — 5 files, no match
- #64122 [landed] 2026-09-03T18:35:06Z chore: remove `outFile`,`module:amd` config from test cases (#64122) — 1105 files, no match
- #64156 [landed] 2026-09-03T21:32:27Z Add tools/custom-gcl.exe.hash to .gitignore (#64156) — 1 files, no match
- #63893 [landed] 2026-09-03T21:38:15Z API: add getChildren and token getters to Node (#63893) — 7 files, no match
- #64146 [landed] 2026-09-04T14:42:05Z Fix completions inside tuple types suggesting value symbols (#64146) — 2 files, no match
- #64133 [landed] 2026-09-04T16:28:42Z Add auto-import retry to getCompletionsAtPosition in API (#64133) — 2 files, no match
- #64163 [landed] 2026-09-04T17:22:07Z Decouple snapshot ownership from project.Session so api.Session only uses one in LSP mode (#64163) — 18 files, no match
- #64164 [landed] 2026-09-04T17:43:30Z Handle tuple rest parameters in legacy decorator arity checks (#64164) — 5 files, no match
- #64061 [landed] 2026-09-04T18:25:48Z Add pagination of batch requests (#64061) — 10 files, no match
- #64170 [landed] 2026-09-04T19:22:18Z fix(checker): don't emit typeof for private-named static methods (#64170) — 5 files, no match
- #64165 [landed] 2026-09-04T19:37:19Z Fix crash on private constructors in intersection base types (#64165) — 5 files, no match
- #64141 [landed] 2026-09-04T21:30:59Z Prevent infinite loop in unstable AST JSDoc scanner (#64141) — 2 files, no match
- … 198 more candidates without file matches

### 8. `microsoft/TypeScript#64823@2026-10-19T21:17:47Z`
- PR: https://github.com/microsoft/TypeScript/pull/64823 · removed 2026-10-19T21:17:47Z by github-merge-queue · admitted 2026-10-19T21:07:49Z · group head `0d534ad96f43` · base `d7d39da5c427`
- PR files (27): `packages/typescript/src/api/async/api.ts`, `packages/typescript/src/api/node/node.ts`, `packages/typescript/src/api/proto.generated.ts`, `packages/typescript/src/api/proto.ts`, `packages/typescript/src/api/sync/api.ts`, `packages/typescript/src/ast/astnav.ts`, `packages/typescript/test/async/api.test.ts`, `packages/typescript/test/path.test.ts`, `packages/typescript/test/proto.test.ts`, `packages/typescript/test/sync/api-generators.test.ts`, `packages/typescript/test/sync/api.test.ts`, `packages/typescript/test/sync/ast.test.ts`, `tsc/internal/api/nodehandle_test.go`, `tsc/internal/api/projecthandle_test.go`, `tsc/internal/api/proto.go`, `tsc/internal/api/session.go`, `tsc/internal/api/session_apistate_test.go`, `tsc/internal/api/session_batch_test.go`, `tsc/internal/api/session_completion_test.go`, `tsc/internal/api/session_createprogram_test.go`, `tsc/internal/api/session_module_resolution_test.go`, `tsc/internal/api/session_requestfilesystem_test.go`, `tsc/internal/api/session_symbolresponse_test.go`, `tsc/internal/compiler/program.go`, `tsc/internal/project/project.go` …
- head at attempt `69054b32d569` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-15T20:35:28Z; head at next event `fe024751d277`; next event {'at': '2026-10-19T22:34:37Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-19T22:34:37Z head `fe024751d2` → merged
- final: MERGED head `fe024751d277` merged 2026-10-19T22:44:44Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `.golangci.yml`, `internal/api/session_createprogram_test.go`, `tsc/internal/api/callbackfs.go`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / go-test** [failure, attempt 1] failed steps ['Tests without Node.js'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/39325075588/job/118308674485
  - annotation failure `.github`:119 Process completed with exit code 1.
  - annotation failure `.github`:361 cannot use response.Projects[0].Id (variable of string type project.ID) as project.Handle value in argument to snapshot.getProgram
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: go-modules-CI-go-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 17642003 of 17642003 (100.0%), 28.0 MBs/sec
Cache Size: ~17 MB (17642003 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/f0110759-605d-43af-b040-bc6814fb622e/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
# github.com/microsoft/TypeScript/tsc/internal/api [github.com/microsoft/TypeScript/tsc/internal/api.test]
##[error]internal/api/session_createprogram_test.go:361:38: cannot use response.Projects[0].Id (variable of string type project.ID) as project.Handle value in argument to snapshot.getProgram
ok  	github.com/microsoft/TypeScript/tsc/cmd/tsc	1.044s
FAIL	github.com/microsoft/TypeScript/tsc/internal/api [build failed]
ok  	github.com/microsoft/TypeScript/tsc/internal/api/encoder	0.007s
ok  	github.com/microsoft/TypeScript/tsc/internal/api/requestfilesystem	0.076s
...
ok  	github.com/microsoft/TypeScript/tsc/internal/vfs/vfstest	0.047s
?   	github.com/microsoft/TypeScript/tsc/internal/vfs/wrapvfs	[no test files]
FAIL
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__061334d9-4a3e-4cb4-b08a-762313e80e28.__actions_cache]
```
- **CI / lint (ubuntu-latest)** [failure, attempt 1] failed steps ['Run npx hereby lint'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/39325075588/job/118308674973
  - annotation failure `.github`:22 Process completed with exit code 1.
  - annotation failure `.github`:361 cannot use response.Projects[0].Id (variable of string type project.ID) as project.Handle value in argument to snapshot.getProgram (typecheck)
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-31e2ae8b597d54840f649b5a34c659dde3a2e5f672f294ade40dc16db0c6d836
Received 75721051 of 75721051 (100.0%), 71.3 MBs/sec
Cache Size: ~72 MB (75721051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/6756839c-5ea5-4169-94d9-3a91b4cc96fe/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-lint-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 54525952 of 141261039 (38.6%), 52.0 MBs/sec
Received 141261039 of 141261039 (100.0%), 89.3 MBs/sec
Cache Size: ~135 MB (141261039 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/47bef66b-2756-4c0e-a105-9b5ae5ec6ffc/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
$ /home/runner/work/TypeScript/TypeScript/tools/custom-gcl run --config ../.golangci.yml
tsc/internal/api/callbackfs.go:1: : # github.com/microsoft/TypeScript/tsc/internal/api [github.com/microsoft/TypeScript/tsc/internal/api.test]
##[error]internal/api/session_createprogram_test.go:361:38: cannot use response.Projects[0].Id (variable of string type project.ID) as project.Handle value in argument to snapshot.getProgram (typecheck)
package api
1 issues:
* typecheck: 1
Error in lint in 6m 40.1s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/custom-gcl run --config ../.golangci.yml` exited with a non-zero status (1)
Completed lint with errors in 6m 40.1s
Failed tasks: lint
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__9e7fb49f-776f-408b-bd8f-83266a7fd156.__actions_cache]
```
- **CI / test (noembed)** [cancelled, attempt 1] failed steps ['Tests'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/39325075588/job/118308675032
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.ubuntu-latest_linux_true_" failed
  - annotation failure `.github`:93 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-31e2ae8b597d54840f649b5a34c659dde3a2e5f672f294ade40dc16db0c6d836
Received 71526747 of 75721051 (94.5%), 68.1 MBs/sec
Received 75721051 of 75721051 (100.0%), 42.8 MBs/sec
Cache Size: ~72 MB (75721051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/39f3a7de-b4d5-4d0d-950e-f320fef6c454/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 23977479 of 23977479 (100.0%), 33.4 MBs/sec
Cache Size: ~23 MB (23977479 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/8fcdd3b3-52ca-4fa8-b3ce-739a292c96e2/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/tsoptions (163ms)

=== Failed
=== FAIL: internal/api  (0.00s)
FAIL	github.com/microsoft/TypeScript/tsc/internal/api [build failed]

=== Errors
...
DONE 30130 tests, 4711 skipped, 1 failure, 1 error in 115.632s
Error in test:tsc in 6m 50.7s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/gotestsum --format-hide-empty-pkg --hide-summary skipped -- -tags=noembed ./... --timeout=45m` exited with a non-zero status (1)
Completed test:tsc with errors in 6m 50.7s
Failed tasks: test:tsc
##[error]The operation was canceled.
Post job cleanup.
##[start-action display=Cache Go modules;id=__1e15ec57-79fd-442a-8ce1-8359cd76257e.__actions_cache]
```
- **CI / test (ubuntu-latest)** [failure, attempt 1] failed steps ['Tests'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/39325075588/job/118308675149
  - annotation warning `.github`:17 No files were found with the provided path: tsc/testdata/baselines/local. No artifacts will be uploaded.
  - annotation failure `.github`:93 Process completed with exit code 1.
  - annotation failure `.github`:361 cannot use response.Projects[0].Id (variable of string type project.ID) as project.Handle value in argument to snapshot.getProgram
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-31e2ae8b597d54840f649b5a34c659dde3a2e5f672f294ade40dc16db0c6d836
Received 75721051 of 75721051 (100.0%), 86.7 MBs/sec
Cache Size: ~72 MB (75721051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/3578781e-4855-4be8-b0e3-bcec67d6384a/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 23977479 of 23977479 (100.0%), 23.4 MBs/sec
Cache Size: ~23 MB (23977479 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/fc2d9e39-450b-40fb-a475-59eb1f7c4786/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/testrunner (1m15.055s)

=== Failed
=== FAIL: internal/api  (0.00s)
FAIL	github.com/microsoft/TypeScript/tsc/internal/api [build failed]

=== Errors
##[error]internal/api/session_createprogram_test.go:361:38: cannot use response.Projects[0].Id (variable of string type project.ID) as project.Handle value in argument to snapshot.getProgram

Error in test:tsc in 6m 12.6s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/gotestsum --format-hide-empty-pkg --hide-summary skipped -- ./... --timeout=45m` exited with a non-zero status (1)

DONE 168019 tests, 2143 skipped, 1 failure, 1 error in 173.318s
Completed test:tsc with errors in 6m 12.6s
Failed tasks: test:tsc
##[error]Process completed with exit code 1.
##[group]Run npx hereby baseline-accept
npx hereby baseline-accept
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/39325075588/job/118312876403
  - annotation failure `.github`:76 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-10-19T21:30:15Z commit `fe024751d2` parents=2 Merge upstream/main and adapt API test to project handles — files: `.github/workflows/ci.yml`, `.github/workflows/create-cherry-pick-pr.yml`, `.github/workflows/new-release-branch.yaml`, `.github/workflows/set-version.yaml`, `.github/workflows/sync-branch.yaml`, `packages/typescript/src/api/async/api.ts`, `packages/typescript/src/api/async/client.ts`, `packages/typescript/src/api/options.ts`, `packages/typescript/src/api/sync/api.ts`, `packages/typescript/src/api/sync/client.ts`, `packages/typescript/src/api/sync/generatorSupport.ts`, `packages/typescript/src/api/syncChannel.ts`, `packages/typescript/src/api/timing.ts`, `packages/typescript/src/api/timingDump.ts`, `packages/typescript/test/api-comparison.bench.ts` …
#### Later queue events
added 2026-10-19T22:34:37Z head `fe024751d2`; merged 2026-10-19T22:44:44Z; removed 2026-10-19T22:44:44Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 13, 300 files (truncated at 300)
artefact matches in base files: `tsc/internal/api/session_createprogram_test.go`
#### Candidate partners (11: landed in (t_ci, group creation] + in flight ahead)
- #64843 [landed] 2026-10-16T23:07:44Z Ensure `pathsBasePath` is correctly forwarded from the API (#64843) — **matches: `tsc/internal/api/session_createprogram_test.go`**
- #64832 [landed] 2026-10-15T20:57:39Z Ban network paths wholesale (#64832) — 27 files, no match
- #64836 [landed] 2026-10-15T21:47:53Z Disable ATA when no user cache is available (#64836) — 5 files, no match
- #64839 [landed] 2026-10-15T23:24:37Z Escape quotes in synthesized module specifiers (#64839) — 3 files, no match
- #64840 [landed] 2026-10-16T04:27:33Z Allow CRLF line endings in release workflow whitespace checks (#64840) — 3 files, no match
- #64845 [landed] 2026-10-16T21:25:42Z  Fix incremental diagnostics after global file deletion (#64845) — 17 files, no match
- #64846 [landed] 2026-10-16T22:40:07Z [api] Add timing collection and dump via environment variable (#64846) — 9 files, no match
- #64850 [landed] 2026-10-17T01:10:46Z Reduce the last ~2 years of uncovered top1000 repo failures into local tests (#64850) — 438 files, no match
- #64728 [landed] 2026-10-18T04:47:29Z Cache undefined widening properties per symbol, not per name (#64728) — 8 files, no match
- #64866 [landed] 2026-10-19T18:00:26Z Use supported MicroBuild source-analysis pool (#64866) — 4 files, no match
- #64874 [landed] 2026-10-19T19:55:46Z Update CI workflow to include 'weswigham/*' branches (#64874) — 1 files, no match

### 9. `microsoft/TypeScript#64922@2026-10-29T19:35:58Z`
- PR: https://github.com/microsoft/TypeScript/pull/64922 · removed 2026-10-29T19:35:58Z by github-merge-queue · admitted 2026-10-29T19:21:52Z · group head `0800025c4772` · base `b7cac4f9512e`
- PR files (10): `tsc/internal/compiler/checkerpool.go`, `tsc/internal/compiler/emitter.go`, `tsc/internal/compiler/program.go`, `tsc/testdata/baselines/reference/compiler/noFlakyDeclarationEmitSharedCheckerOrder.js`, `tsc/testdata/baselines/reference/compiler/noFlakyDeclarationEmitSharedCheckerOrder.symbols`, `tsc/testdata/baselines/reference/compiler/noFlakyDeclarationEmitSharedCheckerOrder.types`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-types-in-a-stable-order.js`, `tsc/testdata/tests/cases/compiler/noFlakyDeclarationEmitSharedCheckerOrder.ts`
- head at attempt `a8b94ecb51c8` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-22T11:37:21Z; head at next event `114020cf0ef1`; next event {'at': '2026-10-30T22:05:52Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-30T22:05:52Z head `114020cf0e` → merged
- final: MERGED head `114020cf0ef1` merged 2026-10-30T22:34:33Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `baseline.go`, `home/src/workspaces/project/trace/types_0.json`, `testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js`, `testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibling-types-in-a-stable-order.js`, `testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js`
- base delta to merge commit: 244 files
#### Failing jobs
- **CI / go-test** [failure, attempt 1] failed steps ['Tests without Node.js'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/40939456738/job/123678657474
  - annotation failure `.github`:125 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: go-modules-CI-go-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 17642003 of 17642003 (100.0%), 21.8 MBs/sec
Cache Size: ~17 MB (17642003 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/8e3f6680-8bc8-456c-86a3-523668b84346/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
ok  	github.com/microsoft/TypeScript/tsc/internal/execute/incremental	0.029s
ok  	github.com/microsoft/TypeScript/tsc/internal/execute/tsc	0.010s
--- FAIL: TestGenerateTrace (0.00s)
    --- FAIL: TestGenerateTrace/tsc/generateTrace_creates_static_index_signature_sibling_types_in_a_stable_order (0.04s)
        baseline.go:79: the baseline file /home/runner/work/_temp/tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibling-types-in-a-stable-order.js has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
    --- FAIL: TestGenerateTrace/tsc/generateTrace_creates_index_signature_sibling_types_in_a_stable_order (0.04s)
        baseline.go:79: the baseline file /home/runner/work/_temp/tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
    --- FAIL: TestGenerateTrace/tsc/generateTrace_creates_types_in_a_stable_order (0.05s)
        baseline.go:79: the baseline file /home/runner/work/_temp/tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-types-in-a-stable-order.js has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
FAIL
FAIL	github.com/microsoft/TypeScript/tsc/internal/execute/tsctests	15.666s
ok  	github.com/microsoft/TypeScript/tsc/internal/execute/watchmanager	0.019s
ok  	github.com/microsoft/TypeScript/tsc/internal/format	1.590s
...
ok  	github.com/microsoft/TypeScript/tsc/internal/vfs/vfstest	0.085s
?   	github.com/microsoft/TypeScript/tsc/internal/vfs/wrapvfs	[no test files]
FAIL
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__cbe80a63-eecb-4701-b60a-db15715ee558.__actions_cache]
```
- **CI / test (ubuntu-latest)** [cancelled, attempt 1] failed steps ['Tests'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/40939456738/job/123678657589
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.ubuntu-latest_linux_noemb" failed
  - annotation failure `.github`:55 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-31e2ae8b597d54840f649b5a34c659dde3a2e5f672f294ade40dc16db0c6d836
Received 75721051 of 75721051 (100.0%), 85.2 MBs/sec
Cache Size: ~72 MB (75721051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/c26878cf-34d0-4d69-9ec1-5f5eaad1d80a/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 23977479 of 23977479 (100.0%), 33.2 MBs/sec
Cache Size: ~23 MB (23977479 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/79997aa7-6c7f-4cd2-9dbe-04de0b825536/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/parser (11.93s)
✓  internal/printer (146ms)
##[error]The operation was canceled.
Post job cleanup.
##[start-action display=Cache Go modules;id=__c2f2f903-d5c2-45d3-94f9-4157dcd2acd1.__actions_cache]
```
- **CI / test (noembed)** [failure, attempt 1] failed steps ['Tests', 'Print baseline diff on failure'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/40939456738/job/123678657673
  - annotation failure `.github`:62 Process completed with exit code 1.
  - annotation failure `.github`:98 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-31e2ae8b597d54840f649b5a34c659dde3a2e5f672f294ade40dc16db0c6d836
Received 50555227 of 75721051 (66.8%), 48.2 MBs/sec
Received 75721051 of 75721051 (100.0%), 61.6 MBs/sec
Cache Size: ~72 MB (75721051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/9e3ac4e3-ce1d-4ea9-9d21-9c802adc4057/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 23977479 of 23977479 (100.0%), 26.3 MBs/sec
Cache Size: ~23 MB (23977479 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/8c7aa987-fc84-4fe1-81d5-5aa24cb17b97/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/tsoptions (146ms)

=== Failed
=== FAIL: internal/execute/tsctests TestGenerateTrace/tsc/generateTrace_creates_index_signature_sibling_types_in_a_stable_order (0.03s)
    baseline.go:79: the baseline file /home/runner/work/TypeScript/TypeScript/tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
...
DONE 30498 tests, 4731 skipped, 4 failures in 146.646s
Error in test:tsc in 10m 31s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/gotestsum --format-hide-empty-pkg --hide-summary skipped -- -tags=noembed ./... --timeout=45m` exited with a non-zero status (1)
Completed test:tsc with errors in 10m 31s
Failed tasks: test:tsc
##[error]Process completed with exit code 1.
##[group]Run npx hereby baseline-accept
npx hereby baseline-accept
...
 
 //// [/home/src/workspaces/project/trace/types_0.json] *new* 
##[error]Process completed with exit code 1.
##[group]Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9
with:
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/40939456738/job/123685644836
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64410 (unrelated files): CI | go-test | Tests without Node.js, #64410 (unrelated files): CI | go-test | Tests without Node.js, #65024 (unrelated files): CI | go-test | Tests without Node.js, #65027 (unrelated files): CI | go-test | Tests without Node.js, #65050 (unrelated files): CI | go-test | Tests without Node.js, #65050 (unrelated files): CI | go-test | Tests without Node.js
#### Follow-up commits (removal → next admission/merge)
- 2026-10-30T09:52:59Z commit `f720f22e70` parents=2 Merge remote-tracking branch 'origin/main' into emit-grouped-by-checker — files: `.github/copilot-instructions.md`, `.github/workflows/ci.yml`, `.github/workflows/codeql.yml`, `.github/workflows/scorecard.yml`, `.gitignore`, `CONTRIBUTING.md`, `Herebyfile.mjs`, `package-lock.json`, `package.json`, `packages/typescript-wasip1-wasm/README.md`, `packages/typescript-wasip1-wasm/package.json`, `packages/typescript-wasip1-wasm/src/index.ts`, `packages/typescript-wasip1-wasm/tsconfig.json`, `packages/typescript/README.md`, `packages/typescript/enums/symbolFlags.d.ts` …
- 2026-10-30T09:59:22Z commit `114020cf0e` parents=1 Accept emitPrint trace events in new generateTrace baselines — files: `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-types-in-a-stable-order.js`
#### Later queue events
added 2026-10-30T22:05:52Z head `114020cf0e`; merged 2026-10-30T22:34:33Z; removed 2026-10-30T22:34:33Z merged
#### Comments (removal → next admission or +7 d)
- 2026-10-29T19:37:04Z **jakebailey** (MEMBER): Hm, failures on merge: ⏎  ⏎ ``` ⏎ === Failed ⏎ === FAIL: internal/execute/tsctests TestGenerateTrace/tsc/generateTrace_creates_index_signature_sibling_types_in_a_stable_order (0.03s) ⏎     baseline.go:79: the baseline file /home/runner/work/TypeScript/TypeScript/tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js has changed. (Run `hereby baseline-accept` if the new baseline is correct.) ⏎  ⏎ === FAIL: internal/execute/tsctests TestGenerateTrace/tsc/generateTrace_creates_static_index_signature_sibling_types_in_a_stable_order (0.03s) ⏎     baseline.go:79: the baseline file /home/runner/work/TypeScript/TypeScript/tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibli
- 2026-10-30T10:23:55Z **Andarist** (CONTRIBUTOR): @jakebailey this was benign. I added here `emitPrint` tracing event - and it was missing from the logs in those recently added baselines. I synced with main and resolved this issue so it should be landable now
- 2026-10-30T20:39:36Z **jakebailey** (MEMBER): I like to be _really_ sure ⏎  ⏎ @typescript-bot perf test this faster
- 2026-10-30T20:39:42Z **typescript-automation** (CONTRIBUTOR): Starting jobs; this comment will be updated as builds start and complete. ⏎  ⏎ | Command | Status | Results | ⏎ | ------- | ------ | ------- | ⏎ | `perf test this faster` | [✅ Started](https://typescript.visualstudio.com/cf7ac146-d525-443c-b23c-0d58337efebc/_build/results?buildId=169803) | [👀 Results](https://github.com/microsoft/TypeScript/pull/64922#issuecomment-6533881634) |
- 2026-10-30T21:31:11Z **typescript-automation** (CONTRIBUTOR): @jakebailey ⏎ The results of the perf run you requested are in! ⏎ <details><summary> Here they are:</summary><p> ⏎ <h2>tsc</h2> ⏎ <b>Comparison Report - baseline..pr</b> ⏎ <table border="0" cellpadding="0" cellspacing="0" > ⏎ <thead> ⏎ <tr> ⏎ <th align=left><sub>Metric</sub></th> ⏎ <th align=right><sub>baseline</sub></th> ⏎ <th align=right><sub>pr</sub></th> ⏎ <th align=right><sub>Delta</sub></th> ⏎ <th align=right><sub>Best</sub></th> ⏎ <th align=right><sub>Worst</sub></th> ⏎ <th align=right><sub>p-value</sub></th> ⏎ </tr> ⏎ </thead> ⏎ <tr class="group"><th align=left colspan="7"><sub>Compiler-Unions - native</sub></th></tr> ⏎ <tbody> ⏎ <tr class="measurement scenario0 host0"> ⏎ <td align=left><sub>Errors</sub></td> ⏎ <td align=right><sub>41</sub></td> ⏎ <td align=right><sub>41</sub></td>
#### Base since merge base (compare head…group base): ahead_by 25, 262 files
artefact matches in base files: `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-types-in-a-stable-order.js`
#### Candidate partners (25: landed in (t_ci, group creation] + in flight ahead)
- #64979 [landed] 2026-10-27T21:19:54Z Optimized insertion-ordered symbol tables (#64979) — **matches: `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-static-index-signature-sibling-types-in-a-stable-order.js`, `tsc/testdata/baselines/reference/tsc/generateTrace/generateTrace-creates-types-in-a-stable-order.js`**
- #64926 [landed] 2026-10-22T18:03:14Z Add copilot instructions to avoid excessive change summaries (#64926) — 1 files, no match
- #64909 [landed] 2026-10-22T19:08:38Z Reload cached files for `Created` watch events (#64909) — 7 files, no match
- #64915 [landed] 2026-10-23T19:35:05Z Lazy member resolution for class and interface types (#64915) — 31 files, no match
- #64873 [landed] 2026-10-24T16:26:34Z Don't resolve mapped type members to find their signatures (#64873) — 1 files, no match
- #64884 [landed] 2026-10-26T16:08:24Z Preserve non-module errors for imports without attributes (#64884) — 7 files, no match
- #64972 [landed] 2026-10-27T16:18:00Z Only pre-size the printer buffer when printing a whole file (#64972) — 1 files, no match
- #64856 [landed] 2026-10-27T17:29:15Z Report implicit any errors in function type binding patterns during checking (#64856) — 14 files, no match
- #64960 [landed] 2026-10-27T20:13:14Z  Fix auto-import not offering unsaved exports after auto-imports were computed (#64960) — 2 files, no match
- #64644 [landed] 2026-10-27T21:20:56Z Fix crash in formatter on comment lookalikes in JSX closing tags (#64644) — 6 files, no match
- #64976 [landed] 2026-10-27T22:05:59Z Qualify merged namespace references in import-equals emit (#64976) — 5 files, no match
- #64826 [landed] 2026-10-27T22:20:12Z Update localization files (#64826) — 26 files, no match
- #64594 [landed] 2026-10-27T22:22:42Z Skip non-public members when resolving reverse-mapped types (#64594) — 4 files, no match
- #64876 [landed] 2026-10-27T23:49:28Z Count intersection property names with a plain map and slice (#64876) — 3 files, no match
- #64964 [landed] 2026-10-28T01:10:11Z Speed up union subset checks by scanning sorted constituents (#64964) — 1 files, no match
- #64400 [landed] 2026-10-28T06:58:04Z Run code generation on build (#64400) — 16 files, no match
- #64679 [landed] 2026-10-28T17:41:46Z Add createFileSystemFromSnapshot(oldSnapshot, extraFSLayer) (#64679) — 18 files, no match
- #64867 [landed] 2026-10-28T17:45:54Z Restore behavior of getImmediateAliasedSymbol (#64867) — 4 files, no match
- #64748 [landed] 2026-10-28T20:06:00Z Fix broken augmentExportEquals2 test fixture (#64748) — 5 files, no match
- #64969 [landed] 2026-10-28T21:33:14Z Add a regression test for narrowing NoInfer union constituents of non-generic aliases (#64969) — 3 files, no match
- #64986 [landed] 2026-10-28T21:37:48Z Add a default PGO profile for the compiler (#64986) — 2 files, no match
- #65006 [landed] 2026-10-29T06:05:12Z Fix hang in signature help due to loop in findPrecedingMatchingToken (#65006) — 2 files, no match
- #65005 [landed] 2026-10-29T15:41:01Z Report an error for class declarations in statement position (#65005) — 6 files, no match
- #64921 [landed] 2026-10-29T15:43:54Z Clarify error when content mapper extension ends in a built-in extension (#64921) — 18 files, no match
- #64858 [landed] 2026-10-29T18:25:22Z Bump the github-actions group across 1 directory with 4 updates (#64858) — 2 files, no match

### 10. `microsoft/TypeScript#65050@2026-10-30T15:07:51Z`
- PR: https://github.com/microsoft/TypeScript/pull/65050 · removed 2026-10-30T15:07:51Z by github-merge-queue · admitted 2026-10-30T14:38:26Z · group head `d40817ae55dd` · base `3ed3a7d93320`
- PR files (13): `tsc/internal/diagnostics/loc/cs-CZ.generated.json`, `tsc/internal/diagnostics/loc/de-DE.generated.json`, `tsc/internal/diagnostics/loc/es-ES.generated.json`, `tsc/internal/diagnostics/loc/fr-FR.generated.json`, `tsc/internal/diagnostics/loc/it-IT.generated.json`, `tsc/internal/diagnostics/loc/ja-JP.generated.json`, `tsc/internal/diagnostics/loc/ko-KR.generated.json`, `tsc/internal/diagnostics/loc/pl-PL.generated.json`, `tsc/internal/diagnostics/loc/pt-BR.generated.json`, `tsc/internal/diagnostics/loc/ru-RU.generated.json`, `tsc/internal/diagnostics/loc/tr-TR.generated.json`, `tsc/internal/diagnostics/loc/zh-CN.generated.json`, `tsc/internal/diagnostics/loc/zh-TW.generated.json`
- head at attempt `c6b89abad1c0` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-30T07:07:20Z; head at next event `c6b89abad1c0`; next event {'at': '2026-10-30T15:09:29Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-30T15:09:29Z head `c6b89abad1` → merged
- final: MERGED head `c6b89abad1c0` merged 2026-10-30T15:55:41Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `diagnostics_test.go`, `generate.go`
- base delta to merge commit: 3 files
#### Failing jobs
- **CI / go-test** [failure, attempt 1] failed steps ['Tests without Node.js'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41073440668/job/124123231097
  - annotation failure `.github`:123 Process completed with exit code 1.
  - annotation failure `.github`:23 github.com/klauspost/compress@v1.20.0: Get "https://storage.googleapis.com/proxy-golang-org-prod/cad58d59a1ab2996-github.com:klauspost:compress-v1.20.0.zip?Expires=1793452758&GoogleAccessId=gcs-urlsigner-prod%40golang-modproxy.iam.gserviceaccount.com&Signature=UGTEvOyJWM6lA6lV%2BdOK%2FWOznbQvcOQzVwu
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: go-modules-CI-go-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 864787 of 17642003 (4.9%), 0.8 MBs/sec
Received 17642003 of 17642003 (100.0%), 13.5 MBs/sec
Cache Size: ~17 MB (17642003 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/250b14a1-371f-456b-bd34-8cef8a9a9e6a/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
ok  	github.com/microsoft/TypeScript/tsc/internal/core	0.088s
ok  	github.com/microsoft/TypeScript/tsc/internal/debug	0.023s
--- FAIL: TestGenerateLocalizations (10.33s)
    diagnostics_test.go:259: assertion failed: error is not nil: exit status 1: go: downloading github.com/klauspost/compress v1.20.0
##[error]        generate.go:23:2: github.com/klauspost/compress@v1.20.0: Get "https://storage.googleapis.com/proxy-golang-org-prod/cad58d59a1ab2996-github.com:klauspost:compress-v1.20.0.zip?Expires=1793452758&GoogleAccessId=gcs-urlsigner-prod%40golang-modproxy.iam.gserviceaccount.com&Signature=UGTEvOyJWM6lA6lV%2BdOK%2FWOznbQvcOQzVwuqxQj1ON1r7S8uwPTIFUJVoJHP6i28VjTMh25myRRyqRQ7gKqxzZsphNovz5TeHZUe
        
FAIL
FAIL	github.com/microsoft/TypeScript/tsc/internal/diagnostics	10.369s
?   	github.com/microsoft/TypeScript/tsc/internal/diagnosticwriter	[no test files]
?   	github.com/microsoft/TypeScript/tsc/internal/evaluator	[no test files]
...
ok  	github.com/microsoft/TypeScript/tsc/internal/vfs/vfstest	0.084s
?   	github.com/microsoft/TypeScript/tsc/internal/vfs/wrapvfs	[no test files]
FAIL
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__e6862aee-7447-4442-9be3-b0810e769985.__actions_cache]
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41073440668/job/124138366578
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, copilot-pull-request-reviewer=success, extension=success, format=success, generate=success, go-test=success, go-test-wasm=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64410 (unrelated files): CI | go-test | Tests without Node.js, #64922 (unrelated files): CI | go-test | Tests without Node.js, #65012 (unrelated files): CI | go-test | Tests without Node.js, #65024 (unrelated files): CI | go-test | Tests without Node.js, #65027 (unrelated files): CI | go-test | Tests without Node.js
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-30T15:09:29Z head `c6b89abad1`; removed 2026-10-30T15:55:40Z merged; merged 2026-10-30T15:55:41Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 3, 71 files
artefact matches in base files: none
#### Candidate partners (5: landed in (t_ci, group creation] + in flight ahead)
- #64789 [in_flight]   — 3 files, no match
- #65031 [in_flight]   — 1 files, no match
- #64907 [landed] 2026-10-30T13:35:21Z Add extra tests for various uncovered parts of the code (#64907) — 67 files, no match
- #65031 [landed] 2026-10-30T14:21:30Z Size new arena chunks from the previous chunk's capacity (#65031) — 1 files, no match
- #64789 [landed] 2026-10-30T14:36:40Z Share complete union and intersection property cache entries (#64789) — 3 files, no match

### 11. `microsoft/TypeScript#64410@2026-10-30T15:30:45Z`
- PR: https://github.com/microsoft/TypeScript/pull/64410 · removed 2026-10-30T15:30:45Z by github-merge-queue · admitted 2026-10-30T14:43:21Z · group head `087dd39cbcce` · base `c7d9c73e94a2`
- PR files (12): `tsc/internal/checker/exports.go`, `tsc/internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go`, `tsc/internal/fourslash/tests/inlayHintsTupleRestTrailing_test.go`, `tsc/internal/ls/inlay_hints.go`, `tsc/internal/ls/signaturehelp.go`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsInteractiveRestParameters2.baseline`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsOptionalParameterAfterTupleSpread.baseline`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsOptionalTrailingAfterTupleSpread.baseline`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsOptionalTrailingTupleAfterSpread.baseline`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsRestParameters2.baseline`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsSingleRestWithSpreadAndSuffix.baseline`, `tsc/testdata/baselines/reference/fourslash/inlayHints/inlayHintsTupleRestTrailing.baseline`
- head at attempt `29e710b3d4f2` (timeline proxy (squash queue; committedDate)); t_ci 2026-09-25T22:52:12Z; head at next event `e4af00fd764a`; next event {'at': '2026-10-30T19:42:18Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-30T19:42:18Z head `e4af00fd76` → merged
- final: MERGED head `e4af00fd764a` merged 2026-10-30T20:17:55Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `.golangci.yml`, `internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go`, `internal/fourslash/tests/inlayHintsTupleRestTrailing_test.go`, `tools/scripts/wasm/go-wasip1-exec.mts`, `tsc/internal/fourslash/tests/NavigationBarJsDoc_test.go`
- base delta to merge commit: 41 files
#### Failing jobs
- **CI / go-test-wasm** [failure, attempt 1] failed steps ['Run npx hereby test:wasm'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41077847419/job/124138715453
  - annotation failure `.github`:97 Process completed with exit code 1.
  - annotation failure `.github`:31 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:59 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:47 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:34 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:22 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-a72425d7391c0ebdfb710b3a33dd8b15196ff683407b9e63dd2f97858a138cef
Received 29360128 of 103768147 (28.3%), 28.0 MBs/sec
Received 99573843 of 103768147 (96.0%), 47.5 MBs/sec
Received 103768147 of 103768147 (100.0%), 33.1 MBs/sec
Cache Size: ~99 MB (103768147 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/ff8af0e0-8eb1-4e8f-b052-6a2b16a325da/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-go-test-wasm-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 23804051 of 23804051 (100.0%), 27.7 MBs/sec
Cache Size: ~23 MB (23804051 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/480db06d-50c4-491b-b9ce-dcd21bb89f61/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/testrunner (13m45.008s)

=== Failed
=== FAIL: internal/fourslash/tests  (0.00s)
FAIL	github.com/microsoft/TypeScript/tsc/internal/fourslash/tests [build failed]

=== Errors
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:22:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences

##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:34:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences

##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:47:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences

##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:59:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences

##[error]internal/fourslash/tests/inlayHintsTupleRestTrailing_test.go:31:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences


DONE 163611 tests, 1765 skipped, 1 failure, 5 errors in 971.698s
Error in test:wasm in 21m 31.4s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/gotestsum --format-hide-empty-pkg --hide-summary skipped -- -timeout=60m "-exec=node --no-warnings --stack-size=8192 \"/home/runner/work/TypeScript/TypeScript/tools/scripts/wasm/go-wasip1-exec.mts\"" ./...` exited with a non-zero status (1)
Completed test:wasm with errors in 21m 31.4s
Failed tasks: test:wasm
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__a4d9f64a-e256-4623-b746-026e6e8c1f69.__actions_cache]
```
- **CI / go-test** [failure, attempt 1] failed steps ['Tests without Node.js'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41077847419/job/124138715541
  - annotation failure `.github`:124 Process completed with exit code 1.
  - annotation failure `.github`:31 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:59 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:47 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:34 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:22 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
Cache hit for: go-modules-CI-go-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 864787 of 17642003 (4.9%), 0.8 MBs/sec
Received 13447699 of 17642003 (76.2%), 6.4 MBs/sec
Received 17642003 of 17642003 (100.0%), 8.1 MBs/sec
Cache Size: ~17 MB (17642003 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/29035c9b-11ed-4976-827a-84bd1ff7ba81/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
?   	github.com/microsoft/TypeScript/tsc/internal/fourslash	[no test files]
# github.com/microsoft/TypeScript/tsc/internal/fourslash/tests_test [github.com/microsoft/TypeScript/tsc/internal/fourslash/tests.test]
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:22:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:34:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:47:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:59:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsTupleRestTrailing_test.go:31:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
FAIL	github.com/microsoft/TypeScript/tsc/internal/fourslash/tests [build failed]
?   	github.com/microsoft/TypeScript/tsc/internal/fourslash/tests/util	[no test files]
ok  	github.com/microsoft/TypeScript/tsc/internal/fswatch	19.190s
...
ok  	github.com/microsoft/TypeScript/tsc/internal/vfs/vfstest	0.059s
?   	github.com/microsoft/TypeScript/tsc/internal/vfs/wrapvfs	[no test files]
FAIL
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__eb115f6d-b771-484a-a303-5d3cd8a7a07c.__actions_cache]
```
- **CI / lint (ubuntu-latest)** [failure, attempt 1] failed steps ['Run npx hereby lint'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41077847419/job/124138715595
  - annotation failure `.github`:26 Process completed with exit code 1.
  - annotation failure `.github`:31 unknown field InlayHints in struct literal of type lsutil.UserPreferences (typecheck)
  - annotation failure `.github`:59 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:47 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:34 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation failure `.github`:22 unknown field InlayHints in struct literal of type lsutil.UserPreferences
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-a72425d7391c0ebdfb710b3a33dd8b15196ff683407b9e63dd2f97858a138cef
Received 67108864 of 103768147 (64.7%), 63.9 MBs/sec
Received 103768147 of 103768147 (100.0%), 75.4 MBs/sec
Cache Size: ~99 MB (103768147 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/7ab7e557-0851-4746-9b11-74298592ac6c/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-lint-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 88080384 of 141261039 (62.4%), 84.0 MBs/sec
Received 141261039 of 141261039 (100.0%), 98.0 MBs/sec
Cache Size: ~135 MB (141261039 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/04d4c1e8-bbe5-4d5d-b62a-1f755c6299ca/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
$ /home/runner/work/TypeScript/TypeScript/tools/custom-gcl run --config ../.golangci.yml
tsc/internal/fourslash/tests/NavigationBarJsDoc_test.go:1: : # github.com/microsoft/TypeScript/tsc/internal/fourslash/tests_test [github.com/microsoft/TypeScript/tsc/internal/fourslash/tests.test]
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:22:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:34:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:47:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go:59:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences
##[error]internal/fourslash/tests/inlayHintsTupleRestTrailing_test.go:31:70: unknown field InlayHints in struct literal of type lsutil.UserPreferences (typecheck)
package fourslash_test
1 issues:
* typecheck: 1
Error in lint in 6m 30.4s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/custom-gcl run --config ../.golangci.yml` exited with a non-zero status (1)
Completed lint with errors in 6m 30.4s
Failed tasks: lint
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__86c6edfb-2560-48ec-9d1d-041c528b7c36.__actions_cache]
```
- **CI / test (ubuntu-latest)** [cancelled, attempt 1] failed steps ['Tests'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41077847419/job/124138715606
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.ubuntu-latest_linux_noemb" failed
  - annotation failure `.github`:54 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-a72425d7391c0ebdfb710b3a33dd8b15196ff683407b9e63dd2f97858a138cef
Received 8388608 of 103768147 (8.1%), 8.0 MBs/sec
Received 67108864 of 103768147 (64.7%), 32.0 MBs/sec
Received 103768147 of 103768147 (100.0%), 42.0 MBs/sec
Cache Size: ~99 MB (103768147 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/c2785fac-ec53-4326-a708-23a914e5fc6e/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 19783175 of 23977479 (82.5%), 18.9 MBs/sec
Received 19783175 of 23977479 (82.5%), 9.4 MBs/sec
Received 19783175 of 23977479 (82.5%), 6.3 MBs/sec
Received 19783175 of 23977479 (82.5%), 4.7 MBs/sec
Received 23977479 of 23977479 (100.0%), 4.6 MBs/sec
Cache Size: ~23 MB (23977479 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/e34cd5f9-e864-4572-bed3-bd7cf483971f/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/packagejson (11ms)
✓  internal/lsp/lspwatcher (572ms)
##[error]The operation was canceled.
Post job cleanup.
##[start-action display=Cache Go modules;id=__6b5a8ae3-f332-4118-87fc-bbda08610fc7.__actions_cache]
```
- **CI / test (noembed)** [failure, attempt 1] failed steps ['Tests'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41077847419/job/124138715943
  - annotation warning `.github`:17 No files were found with the provided path: tsc/testdata/baselines/local. No artifacts will be uploaded.
  - annotation failure `.github`:103 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-a72425d7391c0ebdfb710b3a33dd8b15196ff683407b9e63dd2f97858a138cef
Received 50331648 of 103768147 (48.5%), 48.0 MBs/sec
Received 103768147 of 103768147 (100.0%), 75.8 MBs/sec
Cache Size: ~99 MB (103768147 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/aaec50bd-2a4b-489d-ac7f-065e9ac88b55/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-9683b346561db367095ca01f22c832a25a7f5da7217d8ea6dea261eff999dc5b
Received 23977479 of 23977479 (100.0%), 25.5 MBs/sec
Cache Size: ~23 MB (23977479 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/944c71fa-aa07-4eb1-9e50-aab0240c54cf/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✓  internal/tsoptions (289ms)

=== Failed
=== FAIL: internal/fourslash/tests  (0.00s)
FAIL	github.com/microsoft/TypeScript/tsc/internal/fourslash/tests [build failed]

=== Errors
...
DONE 25873 tests, 98 skipped, 1 failure, 5 errors in 78.826s
Error in test:tsc in 8m 54.8s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/gotestsum --format-hide-empty-pkg --hide-summary skipped -- -tags=noembed ./... --timeout=45m` exited with a non-zero status (1)
Completed test:tsc with errors in 8m 54.8s
Failed tasks: test:tsc
##[error]Process completed with exit code 1.
##[group]Run npx hereby baseline-accept
npx hereby baseline-accept
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41077847419/job/124150837979
  - annotation failure `.github`:84 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64922 (unrelated files): CI | go-test | Tests without Node.js, #65012 (unrelated files): CI | go-test | Tests without Node.js, #65050 (unrelated files): CI | go-test | Tests without Node.js
#### Follow-up commits (removal → next admission/merge)
- 2026-10-30T18:29:59Z commit `4181cf0e9b` parents=2 Merge remote-tracking branch 'upstream/main' into inlay-hints-tuple-rest-reuse — files: `.dprint.jsonc`, `.github/actions/setup-go/action.yml`, `.github/copilot-instructions.md`, `.github/skills/api-client/SKILL.md`, `.github/skills/mcfly/SKILL.md`, `.github/skills/restack/SKILL.md`, `.github/skills/security-report-check/SKILL.md`, `.github/workflows/accept-baselines-fix-lints.yaml`, `.github/workflows/bump-vscode-typescript.yml`, `.github/workflows/ci.yml`, `.github/workflows/codeql.yml`, `.github/workflows/copilot-setup-steps.yml`, `.github/workflows/create-cherry-pick-pr.yml`, `.github/workflows/new-release-branch.yaml`, `.github/workflows/scorecard.yml` …
- 2026-10-30T18:41:22Z commit `e4af00fd76` parents=1 Adapt tuple hint tests to flattened user preferences — files: `tsc/internal/fourslash/tests/inlayHintsRestTrailingSpreadEdgeCases_test.go`, `tsc/internal/fourslash/tests/inlayHintsTupleRestTrailing_test.go`
#### Later queue events
added 2026-10-30T19:42:18Z head `e4af00fd76`; merged 2026-10-30T20:17:55Z; removed 2026-10-30T20:17:55Z merged
#### Comments (removal → next admission or +7 d)
- 2026-10-30T18:23:27Z **andrewbranch** (MEMBER): Looks like this needs a merge with main.
- 2026-10-30T18:43:01Z **jakebailey** (MEMBER): Should be fixed now
#### Base since merge base (compare head…group base): ahead_by 201, 300 files (truncated at 300)
artefact matches in base files: `.golangci.yml`
#### Candidate partners (190: landed in (t_ci, group creation] + in flight ahead)
- #64554 [landed] 2026-09-30T21:34:10Z [api] Ensure completion symbols returned to API always come from the current snapshot (#64554) — **matches: `.golangci.yml`**
- #64174 [landed] 2026-10-29T23:25:28Z Add wasip1 support, enabling CLI, API, browser, sync/async (#64174) — **matches: `tools/scripts/wasm/go-wasip1-exec.mts`**
- #64871 [in_flight]   — 3 files, no match
- #64158 [landed] 2026-09-25T22:57:58Z Build Orchestrator API  (#64158) — 16 files, no match
- #64452 [landed] 2026-09-25T23:39:41Z Match Strada's global diagnostic collection, hide non-diag global errors in editor (#64452) — 17 files, no match
- #64454 [landed] 2026-09-28T16:59:41Z Replace vscode l10n-dev with local localization generator (#64454) — 5 files, no match
- #64455 [landed] 2026-09-28T17:16:54Z Add getJSDocCommentsAndTags back with functionality of 6.0 (#64455) — 3 files, no match
- #64504 [landed] 2026-09-28T17:34:22Z Avoid npm bin relinking during extension version bump (#64504) — 1 files, no match
- #64499 [landed] 2026-09-28T18:19:41Z Only check properties with multiple declarations for never-reduction (#64499) — 1 files, no match
- #64507 [landed] 2026-09-28T18:30:01Z Restore OneLoc LCL files for localization onboarding (#64507) — 13 files, no match
- #64485 [landed] 2026-09-28T18:39:25Z Report unused locals in class static blocks (#64485) — 6 files, no match
- #64096 [landed] 2026-09-28T18:47:03Z feat: add es2026 as a valid target and lib (#64096) — 560 files, no match
- #64503 [landed] 2026-09-28T18:48:45Z Fix AST generation of diamond inheritance and add missing DeclarationBase extends (#64503) — 5 files, no match
- #64194 [landed] 2026-09-28T19:55:38Z fix(checker): cap template literal type size to avoid unbounded growth (#64194) — 6 files, no match
- #64481 [landed] 2026-09-28T22:01:20Z Don't reduce intersections of mappings of the same object type (#64481) — 5 files, no match
- #64517 [landed] 2026-09-28T23:11:10Z Bump vscode-typescript to 1.0.0 (#64517) — 2 files, no match
- #64471 [landed] 2026-09-28T23:26:56Z Fix crash in `isolatedDeclarations` on `this.x = …` assignments (#64471) — 12 files, no match
- #64514 [landed] 2026-09-28T23:34:38Z Cache Go modules in CI (#64514) — 3 files, no match
- #64372 [landed] 2026-09-29T02:49:13Z Restore idempotency to `resolveObjectTypeMembers` (#64372) — 15 files, no match
- #64470 [landed] 2026-09-29T04:25:53Z Fixed a crash on JSX emit trying to emit unexpectedly recovered `BinaryExpression` in a JSX attribute (#64470) — 8 files, no match
- #64493 [landed] 2026-09-29T07:57:29Z Don't let `append` overwrite sibling results in `tspath.GetCommonParents` (#64493) — 2 files, no match
- #64521 [landed] 2026-09-29T14:42:33Z check intersection props for never-reduction in a stable order (#64521) — 1 files, no match
- #64447 [landed] 2026-09-29T17:07:50Z [api] Improve callback FS (#64447) — 19 files, no match
- #64523 [landed] 2026-09-29T17:08:44Z Fix regression reporting TS2565 for inherited class fields reassigned in JS (#64523) — 4 files, no match
- #64468 [landed] 2026-09-29T17:26:03Z Prevent getTypeAtLocation crash on type-only import clause (#64468) — 2 files, no match
- #64422 [landed] 2026-09-29T18:32:36Z fix(64421): convert nested rest bindings to assignment targets (#64422) — 9 files, no match
- #63989 [landed] 2026-09-29T18:33:20Z Fix panic in declaration emit for `export default` arrow/function expression with unnameable inferred return type (#63989) — 11 files, no match
- #64537 [landed] 2026-09-29T18:34:00Z Verify VSIX signatures with vsce (#64537) — 3 files, no match
- #64519 [landed] 2026-09-29T19:19:02Z Better manage Program options lifetimes (#64519) — 24 files, no match
- #64540 [landed] 2026-09-29T19:20:21Z Bump vscode-typescript to 1.0.1 (#64540) — 2 files, no match
- #63969 [landed] 2026-09-29T21:04:24Z Avoid cloning cached declaration types after truncation (#63969) — 11 files, no match
- #64460 [landed] 2026-09-29T21:04:59Z Fix declaration maps for export assignment expressions (#64460) — 9 files, no match
- #64541 [landed] 2026-09-29T21:06:02Z Use package feed proxy for global npm installs (#64541) — 1 files, no match
- #64366 [landed] 2026-09-29T21:07:58Z Watch projects and program files close to the filesystem root (#64366) — 5 files, no match
- #64479 [landed] 2026-09-29T21:30:14Z Fix flaky diagnostic added by declaration emit for untyped module imports (#64479) — 15 files, no match
- #64542 [landed] 2026-09-29T22:28:13Z Fix extension publisher approval job compilation (#64542) — 1 files, no match
- #64518 [landed] 2026-09-29T22:37:21Z [api] Make binder-produced symbols owned by SourceFiles in the client, like the server and 6.0 (#64518) — 32 files, no match
- #64543 [landed] 2026-09-29T23:01:40Z Enforce exclusive checker acquisition (#64543) — 11 files, no match
- #64547 [landed] 2026-09-30T06:06:46Z Update Azure pipeline Node installation task (#64547) — 2 files, no match
- #64545 [landed] 2026-09-30T15:10:43Z Add export modifiers to other expando exports of namespaces on all codepaths which add export declarations (#64545) — 5 files, no match
- #64482 [landed] 2026-09-30T15:36:44Z Fix flaky diagnostic added by declaration emit through `MarkLinkedReferencesRecursively` (#64482) — 5 files, no match
- #64461 [landed] 2026-09-30T15:53:20Z Report cyclic structures and truncation during declaration emit (#64461) — 31 files, no match
- #64525 [landed] 2026-09-30T16:35:04Z Avoid contextually typing static properties by their own class to prevent spurious circularities (#64525) — 5 files, no match
- #64243 [landed] 2026-09-30T16:41:32Z fix: disallow NoSubstitutionTemplate in module import attribute types (#64243) — 3 files, no match
- #64530 [landed] 2026-09-30T17:01:51Z Keep a pure return type inference filtered by its constraint in a recursive call resolution (#64530) — 5 files, no match
- #64559 [landed] 2026-09-30T17:58:49Z Disable publish template steps for VSIX publish jobs (#64559) — 1 files, no match
- #64522 [landed] 2026-09-30T18:09:44Z Fix moduleResolution -> customConditions test to actually apply both conditions (#64522) — 4 files, no match
- #64555 [landed] 2026-09-30T20:25:12Z Switch signing command to msbuild (#64555) — 5 files, no match
- #64553 [landed] 2026-09-30T20:32:32Z Cache inferences made from type arguments (#64553) — 5 files, no match
- #64558 [landed] 2026-09-30T23:51:27Z Preserve reverse mapped types in declaration emit (#64558) — 10 files, no match
- #64574 [landed] 2026-10-01T18:02:01Z fix with statement crash (#64574) — 6 files, no match
- #64566 [landed] 2026-10-01T18:07:46Z Stabilize merged declaration diagnostic ownership (#64566) — 7 files, no match
- #64571 [landed] 2026-10-01T18:11:54Z [api] Add `getSymbol(decl)` (#64571) — 12 files, no match
- #64457 [landed] 2026-10-01T18:16:41Z Generate compiler option definitions, create JSON schema (#64457) — 114 files, no match
- #64556 [landed] 2026-10-01T18:18:57Z Detect cycles while serializing array and tuple types (#64556) — 15 files, no match
- #64573 [landed] 2026-10-01T20:01:05Z Fix export= class visibility alongside top-level export type (#64573) — 60 files, no match
- #64093 [landed] 2026-10-01T20:24:04Z feat: add Promise.allKeyed and Promise.allSettledKeyed to esnext (#64093) — 25 files, no match
- #64577 [landed] 2026-10-01T20:41:56Z Update Security Information (#64577) — 1 files, no match
- #64544 [landed] 2026-10-01T23:32:08Z Typed path prep bugfixes (#64544) — 282 files, no match
- #64578 [landed] 2026-10-01T23:56:38Z Elide empty named imports next to a default import under verbatimModuleSyntax (#64578) — 5 files, no match
- … 130 more candidates without file matches

### 12. `microsoft/TypeScript#64982@2026-11-03T20:29:22Z`
- PR: https://github.com/microsoft/TypeScript/pull/64982 · removed 2026-11-03T20:29:22Z by github-merge-queue · admitted 2026-11-03T20:01:45Z · group head `a26507742b35` · base `fcf9a048aff0`
- PR files (5): `tsc/internal/transformers/tstransforms/typeeraser.go`, `tsc/testdata/baselines/reference/compiler/legacyDecoratorAbstractComputedProperty.js`, `tsc/testdata/baselines/reference/compiler/legacyDecoratorAbstractPropertyDefine.js`, `tsc/testdata/tests/cases/compiler/legacyDecoratorAbstractComputedProperty.ts`, `tsc/testdata/tests/cases/compiler/legacyDecoratorAbstractPropertyDefine.ts`
- head at attempt `4795480ea461` (timeline proxy (squash queue; committedDate)); t_ci 2026-11-03T03:11:48Z; head at next event `4795480ea461`; next event {'at': '2026-11-03T20:32:00Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-03T20:32:00Z head `4795480ea4` → merged
- final: MERGED head `4795480ea461` merged 2026-11-03T20:56:42Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / package-feed-proxy** [failure, attempt 1] failed steps ['Run npm ci --registry=https://packagefeedproxy.microsoft.io/npm/'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41708788955/job/126171073189
  - annotation failure `.github`:14 Process completed with exit code 152.
```text
shell: /usr/bin/bash --noprofile --norc -e -o pipefail {0}
##[endgroup]
npm error code ECONNRESET
npm error syscall read
npm error errno -104
npm error network read ECONNRESET
npm error network This is a problem related to network connectivity.
npm error network In most cases you are behind a proxy or have bad network settings.
...
npm error network If you are behind a proxy, please make sure that the 'proxy' config is set properly.  See: 'npm help config'
npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-11-03T20_03_33_018Z-debug-0.log
##[error]Process completed with exit code 152.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41708788955/job/126185435459
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, go-test-wasm=success, lint (darwin)=success, lint (dragonfly)=success, lint (freebsd)=success, lint (noembed)=success, lint (solaris)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64193 (unrelated files): CI | required | Check required jobs, #64910 (unrelated files): CI | required | Check required jobs
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-03T20:32:00Z head `4795480ea4`; merged 2026-11-03T20:56:42Z; removed 2026-11-03T20:56:42Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 58, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (10: landed in (t_ci, group creation] + in flight ahead)
- #64682 [in_flight]   — 9 files, no match
- #64659 [landed] 2026-11-03T17:00:03Z Compute signatures of dependent files in parallel on incremental rebuilds (#64659) — 15 files, no match
- #65063 [landed] 2026-11-03T17:53:03Z Fix AST optionality (#65063) — 24 files, no match
- #65073 [landed] 2026-11-03T17:53:08Z Compute CommonJSModuleIndicator in the parser (#65073) — 5 files, no match
- #64108 [landed] 2026-11-03T17:59:55Z Fix call hierarchy file node paths (#64108) — 19 files, no match
- #65093 [landed] 2026-11-03T18:04:47Z Use SymbolTables instead of maps for member layouts (#65093) — 9 files, no match
- #65285 [landed] 2026-11-03T18:54:32Z Reject malformed API string table offsets (#65285) — 4 files, no match
- #64732 [landed] 2026-11-03T19:26:53Z Fix inline JSDoc links in optional type positions (#64732) — 5 files, no match
- #65279 [landed] 2026-11-03T19:27:49Z Erase types in preserved const enum initializers (#65279) — 9 files, no match
- #64682 [landed] 2026-11-03T20:01:27Z Report strict-mode errors for class names eval and arguments (#64682) — 9 files, no match

### 13. `microsoft/TypeScript#64910@2026-11-04T18:44:52Z`
- PR: https://github.com/microsoft/TypeScript/pull/64910 · removed 2026-11-04T18:44:52Z by github-merge-queue · admitted 2026-11-04T18:17:45Z · group head `f2c7a58e6bde` · base `565a5ec6b94a`
- PR files (2): `tools/pipelines/localization-update.yml`, `tools/scripts/preserve-localization-base.mjs`
- head at attempt `52ec0a598f63` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-21T18:33:14Z; head at next event `2c83ad00c8e0`; next event {'at': '2026-11-04T20:34:00Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-04T20:34:00Z head `2c83ad00c8` → merged
- final: MERGED head `2c83ad00c8e0` merged 2026-11-04T21:00:36Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `tools/scripts/preserve-localization-base.mjs`
- base delta to merge commit: 2 files
#### Failing jobs
- **CI / format** [failure, attempt 1] failed steps ['Run npx hereby check:format'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41885767865/job/126769686425
  - annotation failure `.github`:20 Process completed with exit code 1.
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-a72425d7391c0ebdfb710b3a33dd8b15196ff683407b9e63dd2f97858a138cef
Received 103768147 of 103768147 (100.0%), 100.2 MBs/sec
Cache Size: ~99 MB (103768147 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/4f1bebcf-52de-4399-9a43-38228c63a96b/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
Compiling /home/runner/work/TypeScript/TypeScript/node_modules/@jakebailey/dprint-plugin-gofumpt/plugin.wasm
from /home/runner/work/TypeScript/TypeScript/tools/scripts/preserve-localization-base.mjs:
 | Text differed by line endings.
--
Found 1 not formatted file. Run dprint fmt to fix.
Error in check:format in 14.6s
Error: The command `dprint check` exited with a non-zero status (20)
Completed check:format with errors in 14.6s
Failed tasks: check:format
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/41885767865/job/126784858149
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
#64982 (unrelated files): CI | required | Check required jobs
#### Follow-up commits (removal → next admission/merge)
- 2026-11-04T19:15:00Z commit `594da3bf30` parents=2 Merge branch 'main' into better-loc-prs — files: `.dprint.jsonc`, `.editorconfig`, `.git-blame-ignore-revs`, `.gitattributes`, `.github/copilot-instructions.md`, `.github/pull_request_template.md`, `.github/skills/compiler-and-fourslash-tests/SKILL.md`, `.github/skills/mcfly/SKILL.md`, `.github/skills/security-report-check/SKILL.md`, `.github/workflows/ci.yml`, `.github/workflows/codeql.yml`, `.github/workflows/scorecard.yml`, `.gitignore`, `.vscode/settings.template.json`, `.vscode/tasks.json` …
- 2026-11-04T19:15:22Z commit `2c83ad00c8` parents=1 fmt — files: `tools/scripts/preserve-localization-base.mjs`
#### Later queue events
added 2026-11-04T20:34:00Z head `2c83ad00c8`; merged 2026-11-04T21:00:36Z; removed 2026-11-04T21:00:36Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 79, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (80: landed in (t_ci, group creation] + in flight ahead)
- #64989 [in_flight]   — 1 files, no match
- #64586 [landed] 2026-10-21T18:40:33Z Restore index signature details in property hovers (#64586) — 12 files, no match
- #64898 [landed] 2026-10-21T18:47:46Z fix: avoid repeated root scans in no-op builds (#64898) — 4 files, no match
- #64926 [landed] 2026-10-22T18:03:14Z Add copilot instructions to avoid excessive change summaries (#64926) — 1 files, no match
- #64909 [landed] 2026-10-22T19:08:38Z Reload cached files for `Created` watch events (#64909) — 7 files, no match
- #64915 [landed] 2026-10-23T19:35:05Z Lazy member resolution for class and interface types (#64915) — 31 files, no match
- #64873 [landed] 2026-10-24T16:26:34Z Don't resolve mapped type members to find their signatures (#64873) — 1 files, no match
- #64884 [landed] 2026-10-26T16:08:24Z Preserve non-module errors for imports without attributes (#64884) — 7 files, no match
- #64972 [landed] 2026-10-27T16:18:00Z Only pre-size the printer buffer when printing a whole file (#64972) — 1 files, no match
- #64856 [landed] 2026-10-27T17:29:15Z Report implicit any errors in function type binding patterns during checking (#64856) — 14 files, no match
- #64960 [landed] 2026-10-27T20:13:14Z  Fix auto-import not offering unsaved exports after auto-imports were computed (#64960) — 2 files, no match
- #64979 [landed] 2026-10-27T21:19:54Z Optimized insertion-ordered symbol tables (#64979) — 109 files, no match
- #64644 [landed] 2026-10-27T21:20:56Z Fix crash in formatter on comment lookalikes in JSX closing tags (#64644) — 6 files, no match
- #64976 [landed] 2026-10-27T22:05:59Z Qualify merged namespace references in import-equals emit (#64976) — 5 files, no match
- #64826 [landed] 2026-10-27T22:20:12Z Update localization files (#64826) — 26 files, no match
- #64594 [landed] 2026-10-27T22:22:42Z Skip non-public members when resolving reverse-mapped types (#64594) — 4 files, no match
- #64876 [landed] 2026-10-27T23:49:28Z Count intersection property names with a plain map and slice (#64876) — 3 files, no match
- #64964 [landed] 2026-10-28T01:10:11Z Speed up union subset checks by scanning sorted constituents (#64964) — 1 files, no match
- #64400 [landed] 2026-10-28T06:58:04Z Run code generation on build (#64400) — 16 files, no match
- #64679 [landed] 2026-10-28T17:41:46Z Add createFileSystemFromSnapshot(oldSnapshot, extraFSLayer) (#64679) — 18 files, no match
- #64867 [landed] 2026-10-28T17:45:54Z Restore behavior of getImmediateAliasedSymbol (#64867) — 4 files, no match
- #64748 [landed] 2026-10-28T20:06:00Z Fix broken augmentExportEquals2 test fixture (#64748) — 5 files, no match
- #64969 [landed] 2026-10-28T21:33:14Z Add a regression test for narrowing NoInfer union constituents of non-generic aliases (#64969) — 3 files, no match
- #64986 [landed] 2026-10-28T21:37:48Z Add a default PGO profile for the compiler (#64986) — 2 files, no match
- #65006 [landed] 2026-10-29T06:05:12Z Fix hang in signature help due to loop in findPrecedingMatchingToken (#65006) — 2 files, no match
- #65005 [landed] 2026-10-29T15:41:01Z Report an error for class declarations in statement position (#65005) — 6 files, no match
- #64921 [landed] 2026-10-29T15:43:54Z Clarify error when content mapper extension ends in a built-in extension (#64921) — 18 files, no match
- #64858 [landed] 2026-10-29T18:25:22Z Bump the github-actions group across 1 directory with 4 updates (#64858) — 2 files, no match
- #65012 [landed] 2026-10-29T19:31:03Z fix: keep JSON.parse reviver optional in es2026 (#65012) — 4 files, no match
- #64928 [landed] 2026-10-29T19:44:51Z Reuse token lookup visitor across AST descent (#64928) — 2 files, no match
- #64603 [landed] 2026-10-29T19:54:46Z Release unused LSP configured projects during idle cleanup (#64603) — 4 files, no match
- #64791 [landed] 2026-10-29T20:52:56Z Lint writes to protected record kind fields (#64791) — 19 files, no match
- #64174 [landed] 2026-10-29T23:25:28Z Add wasip1 support, enabling CLI, API, browser, sync/async (#64174) — 87 files, no match
- #64907 [landed] 2026-10-30T13:35:21Z Add extra tests for various uncovered parts of the code (#64907) — 67 files, no match
- #65031 [landed] 2026-10-30T14:21:30Z Size new arena chunks from the previous chunk's capacity (#65031) — 1 files, no match
- #64789 [landed] 2026-10-30T14:36:40Z Share complete union and intersection property cache entries (#64789) — 3 files, no match
- #64871 [landed] 2026-10-30T14:42:58Z Speed up short-lived checker caches (#64871) — 3 files, no match
- #65050 [landed] 2026-10-30T15:09:29Z Update localization files (#65050) — 13 files, no match
- #65027 [landed] 2026-10-30T15:10:22Z Report overflow when ReadDirectoryChangesW returns zero bytes (#65027) — 2 files, no match
- #65024 [landed] 2026-10-30T15:10:51Z Add lint rule requiring SAFETY comments on unsafe operations (#65024) — 25 files, no match
- #65045 [landed] 2026-10-30T18:59:03Z Reject non-access targets early when matching access references (#65045) — 1 files, no match
- #64868 [landed] 2026-10-30T19:07:45Z Compare names before symbols when matching flow references (#64868) — 1 files, no match
- #64869 [landed] 2026-10-30T19:08:17Z Store merged symbols in a paged symbol link store (#64869) — 1 files, no match
- #64410 [landed] 2026-10-30T19:42:17Z Align inlay hints with trailing tuple arguments (#64410) — 12 files, no match
- #64992 [landed] 2026-10-30T20:38:07Z Speedup keywords lookup with a perfect hash table in GetIdentifierToken (#64992) — 3 files, no match
- #65055 [landed] 2026-10-30T21:17:46Z fix(65053): cover protected optional property completion (#65055) — 1 files, no match
- #65060 [landed] 2026-10-30T21:46:18Z Parenthesize new-expression callees when needed (#65060) — 10 files, no match
- #64922 [landed] 2026-10-30T22:05:52Z Emit the files of each checker in a deterministic order (#64922) — 10 files, no match
- #65067 [landed] 2026-10-30T22:12:03Z Avoid allocating a bool for cached computed names (#65067) — 2 files, no match
- #64737 [landed] 2026-11-02T12:05:25Z Avoid exponential base type search in hasBaseType (#64737) — 4 files, no match
- #65080 [landed] 2026-11-02T18:59:08Z fix(65076): treat literal U+FFFD as a real rune in regex classes (#65080) — 2 files, no match
- #65104 [landed] 2026-11-02T19:05:19Z Reuse programs across edits to files with synthetic imports (#65104) — 7 files, no match
- #65059 [landed] 2026-11-02T19:07:14Z Allow accessing named declared members during a type's resolution (#65059) — 7 files, no match
- #65091 [landed] 2026-11-02T20:08:50Z Fill the config cycle into the TS18000 circularity message (#65091) — 2 files, no match
- #64712 [landed] 2026-11-02T20:44:00Z  Fix compiler option invalidation in incremental builds (#64712) — 279 files, no match
- #65103 [landed] 2026-11-02T21:32:18Z Lint missing diagnostic formatting arguments (#65103) — 11 files, no match
- #65102 [landed] 2026-11-02T22:02:36Z Hide Windows console windows for API subprocesses (#65102) — 3 files, no match
- #65116 [landed] 2026-11-02T23:20:10Z Preserve list and paths options in cached build info (#65116) — 6 files, no match
- #65119 [landed] 2026-11-03T00:19:16Z Add note on readability for filename directives. (#65119) — 1 files, no match
- #65117 [landed] 2026-11-03T00:32:44Z Make auto-import fix ranking a consistent order (#65117) — 3 files, no match
- … 20 more candidates without file matches

### 14. `microsoft/TypeScript#64988@2026-11-06T01:51:06Z`
- PR: https://github.com/microsoft/TypeScript/pull/64988 · removed 2026-11-06T01:51:06Z by github-merge-queue · admitted 2026-11-06T01:23:46Z · group head `90ff53dfe306` · base `7502ae1a2d6a`
- PR files (13): `packages/typescript/scripts/generateSync.ts`, `packages/typescript/src/api/async/api.ts`, `packages/typescript/src/api/proto.generated.ts`, `packages/typescript/src/api/sync/api.ts`, `packages/typescript/test/async/api.test.ts`, `packages/typescript/test/sync/api-generators.test.ts`, `packages/typescript/test/sync/api.test.ts`, `tsc/internal/api/proto.go`, `tsc/internal/api/session.go`, `tsc/internal/api/session_program_test.go`, `tsc/internal/checker/exports.go`, `tsc/internal/checker/types.go`, `tsc/internal/compiler/program.go`
- head at attempt `f22dc74c17ef` (timeline proxy (squash queue; committedDate)); t_ci 2026-11-06T00:50:30Z; head at next event `f22dc74c17ef`; next event {'at': '2026-11-06T06:49:25Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-06T06:49:25Z head `f22dc74c17` → merged
- final: MERGED head `f22dc74c17ef` merged 2026-11-06T07:05:17Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 2 files
#### Failing jobs
- **CI / package-feed-proxy** [failure, attempt 1] failed steps ['Run npm ci --registry=https://packagefeedproxy.microsoft.io/npm/'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/42143585849/job/127649567155
  - annotation failure `.github`:14 Process completed with exit code 152.
```text
shell: /usr/bin/bash --noprofile --norc -e -o pipefail {0}
##[endgroup]
npm error code ECONNRESET
npm error syscall read
npm error errno -104
npm error network read ECONNRESET
npm error network This is a problem related to network connectivity.
npm error network In most cases you are behind a proxy or have bad network settings.
...
npm error network If you are behind a proxy, please make sure that the 'proxy' config is set properly.  See: 'npm help config'
npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-11-06T01_24_29_528Z-debug-0.log
##[error]Process completed with exit code 152.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/42143585849/job/127659075212
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, go-test-wasm=success, lint (darwin)=success, lint (dragonfly)=success, lint (freebsd)=success, lint (noembed)=success, lint (solaris)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-06T06:49:25Z head `f22dc74c17`; removed 2026-11-06T07:05:16Z merged; merged 2026-11-06T07:05:17Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 7, 73 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 15. `microsoft/TypeScript#65397@2026-11-09T18:31:50Z`
- PR: https://github.com/microsoft/TypeScript/pull/65397 · removed 2026-11-09T18:31:50Z by github-merge-queue · admitted 2026-11-09T18:16:24Z · group head `a856bee1eaa2` · base `923d95a95c9e`
- PR files (2): `.github/workflows/codeql.yml`, `.github/workflows/scorecard.yml`
- head at attempt `256c530729a3` (timeline proxy (squash queue; committedDate)); t_ci 2026-11-09T00:54:40Z; head at next event `256c530729a3`; next event {'at': '2026-11-09T19:00:06Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-09T19:00:06Z head `256c530729` → merged
- final: MERGED head `256c530729a3` merged 2026-11-09T19:27:59Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 2 files
#### Failing jobs
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/42672622736/job/129353071592
  - annotation failure `.github`:76 Process completed with exit code 1.
```text
  "result": "abandoned"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, copilot-pull-request-reviewer=success, extension=success, format=success, generate=success, go-test=success, go-test-wasm=success, lint (darwin)=success, lint (dragonfly)=success, lint (freebsd)=success, lint (noembed)=success, lint (solaris)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-09T19:00:06Z head `256c530729`; merged 2026-11-09T19:27:59Z; removed 2026-11-09T19:27:59Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 3, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (5: landed in (t_ci, group creation] + in flight ahead)
- #65408 [in_flight]   — 1 files, no match
- #65407 [in_flight]   — 2 files, no match
- #65373 [landed] 2026-11-09T16:19:44Z Drop old references and code relating to the tsgo name (#65373) — 812 files, no match
- #65407 [landed] 2026-11-09T18:04:01Z Encode LSP messages directly instead of via MarshalJSON (#65407) — 2 files, no match
- #65408 [landed] 2026-11-09T18:04:03Z Collect garbage before writing allocation profiles (#65408) — 1 files, no match

### 16. `microsoft/TypeScript#64396@2026-11-13T19:53:43Z`
- PR: https://github.com/microsoft/TypeScript/pull/64396 · removed 2026-11-13T19:53:43Z by github-merge-queue · admitted 2026-11-13T19:41:50Z · group head `5d7f7acbaa46` · base `43ab5e71163e`
- PR files (3): `tsc/internal/lsp/lsproto/lsp.go`, `tsc/internal/lsp/lsproto/lsp_json_test.go`, `tsc/internal/lsp/server_projectinfo_test.go`
- head at attempt `144cc78960a8` (timeline proxy (squash queue; committedDate)); t_ci 2026-10-03T12:40:40Z; head at next event `144cc78960a8`; next event {'at': '2026-11-13T19:55:51Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-13T19:55:51Z head `144cc78960` → merged
- final: MERGED head `144cc78960a8` merged 2026-11-13T20:09:10Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / package-feed-proxy** [failure, attempt 1] failed steps ['Run npm ci --registry=https://packagefeedproxy.microsoft.io/npm/'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/43494680011/job/132124567396
  - annotation failure `.github`:14 Process completed with exit code 152.
```text
shell: /usr/bin/bash --noprofile --norc -e -o pipefail {0}
##[endgroup]
npm error code ECONNRESET
npm error syscall read
npm error errno -104
npm error network read ECONNRESET
npm error network This is a problem related to network connectivity.
npm error network In most cases you are behind a proxy or have bad network settings.
...
npm error network If you are behind a proxy, please make sure that the 'proxy' config is set properly.  See: 'npm help config'
npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-11-13T19_43_05_167Z-debug-0.log
##[error]Process completed with exit code 152.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/43494680011/job/132130430857
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, lint (noembed)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-13T19:55:51Z head `144cc78960`; removed 2026-11-13T20:09:09Z merged; merged 2026-11-13T20:09:10Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 214, 300 files (truncated at 300)
artefact matches in base files: none
#### Candidate partners (214: landed in (t_ci, group creation] + in flight ahead)
- #64621 [landed] 2026-10-03T17:37:01Z Ensure stable ordering in `getInferTypeParameters` result (#64621) — 5 files, no match
- #64620 [landed] 2026-10-05T16:59:52Z Remove legacy localization handbacks (#64620) — 13 files, no match
- #64624 [landed] 2026-10-05T17:10:43Z Fix idle cache clean timer never being stored on Session (#64624) — 2 files, no match
- #64632 [landed] 2026-10-05T17:54:49Z Restart a file's imports when a later arrival lowers its node_modules depth (#64632) — 3 files, no match
- #64646 [landed] 2026-10-06T00:07:12Z Fix flaky diagnostic on JS constructor-defined properties (#64646) — 16 files, no match
- #64584 [landed] 2026-10-06T16:27:32Z [api] Stop dropping dispose Promises in the async API (#64584) — 12 files, no match
- #64604 [landed] 2026-10-06T16:38:13Z Update DOM types (#64604) — 4 files, no match
- #64649 [landed] 2026-10-06T22:22:19Z Cache one nodebuilder per emit resolver, make emit resolver emit context scoped (#64649) — 20 files, no match
- #64617 [landed] 2026-10-06T22:36:57Z Handle JSDocParameterTag in ast.GetTypeAnnotationNode (#64617) — 1 files, no match
- #64636 [landed] 2026-10-06T22:38:50Z Fix flaky diagnostic added by emit for `typeof import()` type qualifiers (#64636) — 15 files, no match
- #64160 [landed] 2026-10-06T22:51:12Z Exclude top-level imports from document symbols (#64160) — 6 files, no match
- #64633 [landed] 2026-10-06T22:55:16Z Fix crash in decorator metadata emit for decorated object literal members (#64633) — 6 files, no match
- #64637 [landed] 2026-10-06T23:08:37Z [api] Report project reference diagnostics on programs without a config file (#64637) — 2 files, no match
- #64638 [landed] 2026-10-06T23:09:58Z [api] Skip disk-layout import diagnostics for customized module resolutions (#64638) — 4 files, no match
- #64651 [landed] 2026-10-07T17:25:01Z Fix crashes on malformed destructuring assignments during emit (#64651) — 26 files, no match
- #64675 [landed] 2026-10-07T18:41:18Z Try to filter go compiler test files before reading them and building compiler tests (#64675) — 3 files, no match
- #64647 [landed] 2026-10-07T19:28:28Z [api] Expose API client modules from VS Code extension (#64647) — 14 files, no match
- #64640 [landed] 2026-10-07T20:09:37Z fix(64627): reject deferred imports without namespace bindings (#64640) — 18 files, no match
- #64670 [landed] 2026-10-07T20:48:41Z fix(64665): fix emit crash for duplicate private names in decorated classes (#64670) — 8 files, no match
- #64676 [landed] 2026-10-07T21:07:33Z Fix CommonJS export assignments for shadowed names in function-local loops (#64676) — 5 files, no match
- #64642 [landed] 2026-10-07T22:00:26Z Fix `workspace/symbol` crash on an inferred project without a program (#64642) — 2 files, no match
- #64469 [landed] 2026-10-07T22:33:21Z Index re-exporting modules for declaration emit (#64469) — 6 files, no match
- #64674 [landed] 2026-10-07T23:11:24Z Make computed property names always checked, regardless of parent grammar errors (#64674) — 56 files, no match
- #64686 [landed] 2026-10-08T05:40:08Z Move the getDocumentationForSymbol docstring onto the function (#64686) — 1 files, no match
- #64681 [landed] 2026-10-08T15:21:24Z [api] Prepare for beta release (#64681) — 46 files, no match
- #64691 [landed] 2026-10-08T19:50:36Z Shared data symbols (#64691) — 65 files, no match
- #64639 [landed] 2026-10-09T17:11:22Z [api] Answer nested requests on the sync connection in stack order (#64639) — 2 files, no match
- #64664 [landed] 2026-10-09T19:28:37Z Update localization files (#64664) — 28 files, no match
- #64095 [landed] 2026-10-09T21:05:35Z feat: add iterator methods to esnext (#64095) — 52 files, no match
- #64711 [landed] 2026-10-09T23:42:02Z Dense link stores (#64711) — 4 files, no match
- #64505 [landed] 2026-10-12T17:18:57Z fix(64494): fix decorated class names with private member self-references (#64505) — 8 files, no match
- #64696 [landed] 2026-10-12T17:21:00Z Use ensureModifierFlags to calculate jsdoc constructor property modifiers (#64696) — 5 files, no match
- #64599 [landed] 2026-10-12T17:44:45Z Check package reachability before using exports in declarations (#64599) — 6 files, no match
- #64738 [landed] 2026-10-12T18:45:59Z Keep `this` inside functions nested in downleveled static blocks (#64738) — 8 files, no match
- #64739 [landed] 2026-10-12T19:00:52Z Shrink `ValueSymbolLinks` by 16 bytes (#64739) — 2 files, no match
- #64693 [landed] 2026-10-12T20:10:49Z Preserve replacement lib order during sorting (#64693) — 2 files, no match
- #64353 [landed] 2026-10-12T21:46:21Z Fix invalid decorator examples in lib.decorators.d.ts (#64353) — 1 files, no match
- #63424 [landed] 2026-10-12T22:10:02Z Add `Intl.PluralRules.selectRange` typing to es2023.intl (#63424) — 5 files, no match
- #64588 [landed] 2026-10-12T23:05:59Z Restore symbol names in JSX import action titles (#64588) — 6 files, no match
- #64772 [landed] 2026-10-13T17:13:08Z Port missing keyof simplification for generic mapped types with name types (#64772) — 9 files, no match
- #64770 [landed] 2026-10-13T19:31:13Z Fix nil panic when stripInternal elides type alias RHS (#64770) — 5 files, no match
- #64615 [landed] 2026-10-13T20:03:34Z Restore dependency-depth build scheduling (#64615) — 2 files, no match
- #64563 [landed] 2026-10-13T20:03:37Z Build all platforms in parallel in release pipeline (#64563) — 2 files, no match
- #64762 [landed] 2026-10-13T20:06:25Z Fix symbol table kind mask (#64762) — 1 files, no match
- #64741 [landed] 2026-10-13T22:39:30Z Bump the github-actions group across 1 directory with 6 updates (#64741) — 10 files, no match
- #64581 [landed] 2026-10-13T23:21:30Z Add content mapper output extensions (#64581) — 126 files, no match
- #64491 [landed] 2026-10-13T23:26:36Z Match Strada and don't resolve imports of ambient modules declared in the same file (#64491) — 8 files, no match
- #63971 [landed] 2026-10-13T23:28:23Z Fix crash on decorated anonymous class declaration (#63971) — 6 files, no match
- #64755 [landed] 2026-10-13T23:34:23Z [api] Leave a config out of its own extended source files (#64755) — 2 files, no match
- #64648 [landed] 2026-10-14T00:22:31Z Add cache to `getSimplifiedConditionalType` (#64648) — 6 files, no match
- #64773 [landed] 2026-10-14T00:56:25Z Replace nodeData interface with generated AST accessors (#64773) — 7 files, no match
- #64774 [landed] 2026-10-14T00:56:26Z Compact checker type metadata (#64774) — 5 files, no match
- #64793 [landed] 2026-10-14T00:56:27Z Batch allocations of common checker types (#64793) — 1 files, no match
- #64794 [landed] 2026-10-14T00:56:28Z Presize checker type-list cache keys (#64794) — 3 files, no match
- #64795 [landed] 2026-10-14T13:51:10Z Avoid allocating normalized types on interning cache hits (#64795) — 3 files, no match
- #64796 [landed] 2026-10-14T13:53:44Z Compact type mappers and coallocate inference mapper storage (#64796) — 5 files, no match
- #64797 [landed] 2026-10-14T13:56:03Z Move cold value-symbol links out of the hot records (#64797) — 7 files, no match
- #64798 [landed] 2026-10-14T13:56:23Z Recover concrete AST nodes from their embedded headers (#64798) — 6 files, no match
- #64799 [landed] 2026-10-14T13:58:18Z Keep optional symbol tables out of hot symbol records (#64799) — 5 files, no match
- #64800 [landed] 2026-10-14T14:00:42Z Move optional structured type shape into cold storage (#64800) — 9 files, no match
- … 154 more candidates without file matches

### 17. `microsoft/TypeScript#65499@2026-11-17T21:17:27Z`
- PR: https://github.com/microsoft/TypeScript/pull/65499 · removed 2026-11-17T21:17:27Z by github-merge-queue · admitted 2026-11-17T20:59:08Z · group head `cb66b62936b3` · base `21ba970871ef`
- PR files (11): `packages/typescript/src/ast/ast.generated.ts`, `packages/typescript/src/ast/factory.generated.ts`, `packages/typescript/src/ast/is.generated.ts`, `packages/typescript/src/ast/visitor.generated.ts`, `packages/typescript/test/sync/ast.test.ts`, `tools/scripts/tsc/ast.json`, `tools/scripts/tsc/generate-ts-ast.ts`, `tools/scripts/tsc/schema.ts`, `tsc/internal/ast/ast_generated.go`, `tsc/internal/ast/utilities.go`, `tsc/internal/parser/reparser.go`
- head at attempt `cc40e9dd74c1` (timeline proxy (squash queue; committedDate)); t_ci 2026-11-17T01:26:18Z; head at next event `cc40e9dd74c1`; next event {'at': '2026-11-17T21:19:32Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-17T21:19:32Z head `cc40e9dd74` → merged
- final: MERGED head `cc40e9dd74c1` merged 2026-11-17T21:36:36Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 2 files
#### Failing jobs
- **CI / package-feed-proxy** [failure, attempt 1] failed steps ['Run npm ci --registry=https://packagefeedproxy.microsoft.io/npm/'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/44175056042/job/134364091834
  - annotation failure `.github`:14 Process completed with exit code 152.
```text
shell: /usr/bin/bash --noprofile --norc -e -o pipefail {0}
##[endgroup]
npm error code ECONNRESET
npm error syscall read
npm error errno -104
npm error network read ECONNRESET
npm error network This is a problem related to network connectivity.
npm error network In most cases you are behind a proxy or have bad network settings.
...
npm error network If you are behind a proxy, please make sure that the 'proxy' config is set properly.  See: 'npm help config'
npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-11-17T20_59_57_126Z-debug-0.log
##[error]Process completed with exit code 152.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/44175056042/job/134375022301
  - annotation failure `.github`:72 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, extension=success, format=success, generate=success, go-test=success, go-test-wasm=success, lint (darwin)=success, lint (dragonfly)=success, lint (freebsd)=success, lint (noembed)=success, lint (solaris)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-17T21:19:32Z head `cc40e9dd74`; removed 2026-11-17T21:36:35Z merged; merged 2026-11-17T21:36:36Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 21, 100 files
artefact matches in base files: none
#### Candidate partners (8: landed in (t_ci, group creation] + in flight ahead)
- #64385 [in_flight]   — 5 files, no match
- #65506 [landed] 2026-11-17T16:39:47Z Clarify the error when an interface extends a constrained type parameter (#65506) — 6 files, no match
- #65495 [landed] 2026-11-17T18:21:41Z Fix kqueue descriptor ownership across watch replacement (#65495) — 2 files, no match
- #65528 [landed] 2026-11-17T18:37:09Z Update repo docs re: AI activity (#65528) — 3 files, no match
- #65551 [landed] 2026-11-17T19:18:35Z Omit DWARF from race-instrumented test archives (#65551) — 1 files, no match
- #65550 [landed] 2026-11-17T19:41:15Z Publish PR builds from validated, extracted files (#65550) — 2 files, no match
- #65500 [landed] 2026-11-17T20:09:17Z Preserve JSON-RPC error details in string formatting (#65500) — 2 files, no match
- #64385 [landed] 2026-11-17T20:45:17Z Fix panic when declaration emit resolves an oversized tuple type (#64385) — 5 files, no match

### 18. `microsoft/TypeScript#65562@2026-11-19T18:05:55Z`
- PR: https://github.com/microsoft/TypeScript/pull/65562 · removed 2026-11-19T18:05:55Z by github-merge-queue · admitted 2026-11-19T17:54:03Z · group head `4658b88487f6` · base `20448db177e8`
- PR files (9): `tsc/internal/checker/checker.go`, `tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types`, `tsc/testdata/baselines/reference/compiler/homomorphicMappedTypeReinstantiation.symbols`, `tsc/testdata/baselines/reference/compiler/homomorphicMappedTypeReinstantiation.types`, `tsc/testdata/baselines/reference/compiler/homomorphicMappedTypeReinstantiationOverlappingParameters.symbols`, `tsc/testdata/baselines/reference/compiler/homomorphicMappedTypeReinstantiationOverlappingParameters.types`, `tsc/testdata/tests/cases/compiler/homomorphicMappedTypeReinstantiation.ts`, `tsc/testdata/tests/cases/compiler/homomorphicMappedTypeReinstantiationLargeUnion.ts`, `tsc/testdata/tests/cases/compiler/homomorphicMappedTypeReinstantiationOverlappingParameters.ts`
- head at attempt `f095ef45069a` (timeline proxy (squash queue; committedDate)); t_ci 2026-11-18T17:03:31Z; head at next event `a3a7aaed41e7`; next event {'at': '2026-11-19T22:49:51Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-19T22:49:51Z head `a3a7aaed41` → merged
- final: MERGED head `a3a7aaed41e7` merged 2026-11-19T23:06:50Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `TestLocal/declarationEmitUnserializableTypes.ts`, `baseline.go`, `testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types`, `tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types`
- base delta to merge commit: n/a
#### Failing jobs
- **CI / go-test** [failure, attempt 1] failed steps ['Tests without Node.js'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/44582103893/job/135765185944
  - annotation failure `.github`:123 Process completed with exit code 1.
```text
##[endgroup]
Cache hit for: go-modules-CI-go-test-Linux-1.27-36bffd2780f3c1887f2402618edc82db6fbab3d34ca16f7c5353727c98cc08ad
Received 90841431 of 90841431 (100.0%), 96.7 MBs/sec
Cache Size: ~87 MB (90841431 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/7d7d2f7a-e8af-460c-b0ea-a375f02428ea/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
ok  	github.com/microsoft/TypeScript/tsc/internal/stringutil	0.013s
ok  	github.com/microsoft/TypeScript/tsc/internal/symlinks	0.014s
--- FAIL: TestLocal (1.03s)
    --- FAIL: TestLocal/declarationEmitUnserializableTypes.ts (0.06s)
        --- FAIL: TestLocal/declarationEmitUnserializableTypes.ts/type (0.01s)
            baseline.go:79: the baseline file /home/runner/work/_temp/tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
FAIL
FAIL	github.com/microsoft/TypeScript/tsc/internal/testrunner	77.733s
?   	github.com/microsoft/TypeScript/tsc/internal/testutil	[no test files]
?   	github.com/microsoft/TypeScript/tsc/internal/testutil/autoimporttestutil	[no test files]
...
ok  	github.com/microsoft/TypeScript/tsc/internal/vfs/vfstest	0.041s
?   	github.com/microsoft/TypeScript/tsc/internal/vfs/wrapvfs	[no test files]
FAIL
##[error]Process completed with exit code 1.
Post job cleanup.
##[start-action display=Cache Go modules;id=__a6a0ebca-813c-4878-ac0a-671e6739c1fe.__actions_cache]
```
- **CI / test (noembed)** [cancelled, attempt 1] failed steps ['Tests'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/44582103893/job/135765186564
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.ubuntu-latest_linux_true_" failed
  - annotation failure `.github`:88 The operation was canceled.
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-842cc0e5f6079e79946655dcb72a6cde6824d28fb3f9c0e983861a5a298ab8a1
Received 105642231 of 105642231 (100.0%), 300.7 MBs/sec
Cache Size: ~101 MB (105642231 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/31b283ee-fa3c-485e-9e71-86b14a8f3999/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-36bffd2780f3c1887f2402618edc82db6fbab3d34ca16f7c5353727c98cc08ad
Received 96640885 of 96640885 (100.0%), 203.0 MBs/sec
Cache Size: ~92 MB (96640885 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/bdb06c6e-56ce-40e8-9954-3a3832b2defc/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
Finished test:tsc in 10m 42.5s
Completed test:tsc in 10m 42.5s
##[error]The operation was canceled.
Post job cleanup.
##[start-action display=Cache Go modules;id=__cb95a9f3-b321-4ac4-8749-a0fe294d8896.__actions_cache]
```
- **CI / test (ubuntu-latest)** [failure, attempt 1] failed steps ['Tests', 'Print baseline diff on failure'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/44582103893/job/135765186840
  - annotation failure `.github`:30 Process completed with exit code 1.
  - annotation failure `.github`:98 Process completed with exit code 1.
```text
/home/runner/.npm
Cache hit for: node-cache-Linux-x64-npm-842cc0e5f6079e79946655dcb72a6cde6824d28fb3f9c0e983861a5a298ab8a1
Received 105642231 of 105642231 (100.0%), 109.9 MBs/sec
Cache Size: ~101 MB (105642231 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/0e40aefd-5a8f-4316-bca1-15bd90eda53f/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
##[endgroup]
Cache hit for: go-modules-CI-test-Linux-1.27-36bffd2780f3c1887f2402618edc82db6fbab3d34ca16f7c5353727c98cc08ad
Received 92446581 of 96640885 (95.7%), 88.0 MBs/sec
Received 96640885 of 96640885 (100.0%), 83.7 MBs/sec
Cache Size: ~92 MB (96640885 B)
[command]/usr/bin/tar -xf /home/runner/work/_temp/fd641216-a743-47ba-9191-b106c25d0d5e/cache.tzst -P -C /home/runner/work/TypeScript/TypeScript --use-compress-program unzstd
...
✖  internal/testrunner (1m28.574s)

=== Failed
=== FAIL: internal/testrunner TestLocal/declarationEmitUnserializableTypes.ts/type (0.01s)
    baseline.go:79: the baseline file /home/runner/work/TypeScript/TypeScript/tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types has changed. (Run `hereby baseline-accept` if the new baseline is correct.)
...
DONE 170774 tests, 2140 skipped, 3 failures in 287.931s
Error in test:tsc in 10m 33.9s
Error: The command `/home/runner/work/TypeScript/TypeScript/tools/gotestsum --format-hide-empty-pkg --hide-summary skipped -- ./... --timeout=45m` exited with a non-zero status (1)
Completed test:tsc with errors in 10m 33.9s
Failed tasks: test:tsc
##[error]Process completed with exit code 1.
##[group]Run npx hereby baseline-accept
npx hereby baseline-accept
...
     [p in keyof $[k]]: $[k][p] extends "ref" ? resolve<$, k> : $[k][p]
 }>;
##[error]Process completed with exit code 1.
##[group]Run actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9
with:
```
- **CI / required** [failure, attempt 1] failed steps ['Check required jobs'] · log HTTP 200 · https://github.com/microsoft/TypeScript/actions/runs/44582103893/job/135772223060
  - annotation failure `.github`:76 Process completed with exit code 1.
```text
  "result": "failure"
}
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
analyze=success, build=success, codegen=success, copilot-pull-request-reviewer=success, extension=success, format=success, generate=success, go-test=success, go-test-wasm=success, lint (darwin)=success, lint (dragonfly)=success, lint (freebsd)=success, lint (noembed)=success, lint (solaris)=success, lint (ubuntu-latest)=success, lint (windows-latest)=success, misc=success, package-feed-proxy=success, release-build=success, required=success, smoke=success, test (concurrent test programs)=success, test (linux arm64)=success, test (noembed)=success, test (race mode)=success, test (ubuntu-latest)=success, test (windows arm64)=success, test (windows-latest)=success, test extra (ubuntu-latest)=success, test extra (windows-latest)=success, tidy=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-11-19T21:33:22Z commit `7c09c29de9` parents=2 Merge main into copilot/report-typescript-bug — files: `Herebyfile.mjs`, `packages/typescript/enums/emitFlags.d.ts`, `packages/typescript/enums/emitFlags.js`, `packages/typescript/enums/spanMapFeature.d.ts`, `packages/typescript/enums/spanMapFeature.js`, `packages/typescript/enums/spanMapFidelity.d.ts`, `packages/typescript/enums/spanMapFidelity.js`, `packages/typescript/enums/spanMapKind.d.ts`, `packages/typescript/enums/spanMapKind.js`, `packages/typescript/package.json`, `packages/typescript/schemas/contentmapper.schema.json`, `packages/typescript/src/api/async/api.ts`, `packages/typescript/src/api/node/encoder.ts`, `packages/typescript/src/api/node/node.generated.ts`, `packages/typescript/src/api/printer.ts` …
- 2026-11-19T21:50:52Z commit `a3a7aaed41` parents=1 Update baseline after merging main — files: `tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types`
#### Later queue events
added 2026-11-19T22:49:51Z head `a3a7aaed41`; removed 2026-11-19T23:06:49Z merged; merged 2026-11-19T23:06:50Z
#### Comments (removal → next admission or +7 d)
- 2026-11-19T19:03:22Z **jakebailey** (MEMBER): This needs a merge from main and baseline reaccept
#### Base since merge base (compare head…group base): ahead_by 20, 149 files
artefact matches in base files: `tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types`
#### Candidate partners (19: landed in (t_ci, group creation] + in flight ahead)
- #65567 [landed] 2026-11-18T21:01:20Z Revert "Report cyclic structures and truncation during declaration emit" (#65567) — **matches: `tsc/testdata/baselines/reference/compiler/declarationEmitUnserializableTypes.types`**
- #65496 [landed] 2026-11-18T17:30:56Z Return a missing identifier from parseDecoratedExpression when no class follows (#65496) — 19 files, no match
- #65544 [landed] 2026-11-18T18:17:21Z Bound printing of deferred array and tuple references by their node (#65544) — 6 files, no match
- #65318 [landed] 2026-11-18T18:24:00Z Assert checker errors cannot use the Message diagnostic category (#65318) — 1 files, no match
- #65342 [landed] 2026-11-18T18:29:55Z Fix crash in path completions for URLs with a query or fragment (#65342) — 4 files, no match
- #65431 [landed] 2026-11-18T18:30:03Z Report TS1003 for JSX tag and attribute names starting with `#` (#65431) — 11 files, no match
- #65434 [landed] 2026-11-18T18:30:15Z Disallow `timeZone` option in `Temporal.ZonedDateTime.prototype.toLocaleString` (#65434) — 7 files, no match
- #64239 [landed] 2026-11-18T18:37:05Z Fixed a crash related to variadic tuple elements with intersections containing `InstantiableNonPrimitive` (#64239) — 8 files, no match
- #65554 [landed] 2026-11-18T19:38:40Z Prevent LSP position-conversion panic after content mapper failure (#65554) — 2 files, no match
- #65557 [landed] 2026-11-18T21:31:56Z Add missing content-mapper LSP fallbacks (#65557) — 2 files, no match
- #65502 [landed] 2026-11-18T22:48:46Z Stop building invalid type syntax for hover and code fixes (#65502) — 21 files, no match
- #65569 [landed] 2026-11-18T23:53:51Z Fix kqueue file watcher test failing on macOS (#65569) — 2 files, no match
- #64903 [landed] 2026-11-19T00:18:40Z Preserve synthesized node ranges across API serialization (#64903) — 8 files, no match
- #65572 [landed] 2026-11-19T00:38:27Z Update types for SourceFile.jsDoc and JSDocTypeDefTag.typeExpression (#65572) — 8 files, no match
- #65449 [landed] 2026-11-19T16:48:58Z Fix incorrect last bytes sent API timing data from nested requests (#65449) — 2 files, no match
- #64658 [landed] 2026-11-19T16:51:06Z Fix Windows module resolution for reserved path segments (#64658) — 2 files, no match
- #65545 [landed] 2026-11-19T16:51:29Z Update localization files (#65545) — 2 files, no match
- #65493 [landed] 2026-11-19T17:36:30Z Convert patterns in object rest bindings to assignment targets (#65493) — 10 files, no match
- #65498 [landed] 2026-11-19T17:36:46Z Fix CommonJS declaration emit crashes (#65498) — 13 files, no match

