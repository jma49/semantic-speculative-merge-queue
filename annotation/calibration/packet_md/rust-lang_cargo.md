# rust-lang/cargo: annotation packet

Evidence only; no pre-labels.

### 19. `rust-lang/cargo#17437@2026-09-03T20:02:58Z`
- PR: https://github.com/rust-lang/cargo/pull/17437 · removed 2026-09-03T20:02:58Z by github-merge-queue · admitted 2026-09-03T19:46:17Z · group head `99a386c1e1e8` · base `25a7b522656d`
- PR files (1): `src/sources/git/utils.rs`
- head at attempt `69a88681cd73` (merge-group commit parent); t_ci 2026-09-03T19:04:39Z; head at next event `69a88681cd73`; next event {'at': '2026-09-03T20:06:03Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-03T20:06:03Z head `69a88681cd` → merged
- final: MERGED head `69a88681cd73` merged 2026-09-03T20:42:50Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/global_cache_tracker.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/lib.rs`, `crates/cargo-test-support/src/paths.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/bin/capture-last-use.rs`, `src/lib.rs`, `src/main.rs`, `src/util/network/retry.rs`, `src/workspace/source_id.rs`, `tests/build-std/main.rs`, `tests/examples.rs`, `tests/testsuite/main.rs`, `tests/testsuite/ssh.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/33798402714/job/100791570496
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:3829 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/deps/build_std-874764b5c7216bcb)

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.17s
     Running tests/testsuite/main.rs (target/debug/deps/testsuite-79c5a22cdad45ef6)

...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::index_version_filtering ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test collisions::collision_with_root ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::document_only_lib ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dev_deps_with_testing ... ok
test git::dep_with_changed_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::dirty_submodule ... ok
test git::dont_require_submodules_are_checked_out ... ok
...
test global_cache_tracker::max_size ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help ... ok
...
test list_availables::test_list_availables ... ok
test local_registry::depend_on_yanked ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::invalid_dir_bad ... ok
test local_registry::interdependent ... ok
...
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::v2_format_preserved ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
...
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/33798402714/job/100791570590
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:2623 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.62s

     Running tests\build-std\main.rs (target\debug\build\cargo/795a3131ae2cf077\out\build_std-795a3131ae2cf077.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/0f2de6470fce866d\out\testsuite-0f2de6470fce866d.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test cross_publish::simple_cross_package ... ok
test custom_target::changing_spec_rebuilds ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/33798402714/job/100791570669
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:2753 The operation was canceled.
  - annotation notice `.github`:1 "The windows-11-arm label will migrate to use Visual Studio 2026 by default beginning September 21, 2026. For more information see https://github.com/actions/runner-images/issues/14602"
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.32s

     Running tests\build-std\main.rs (target\debug\deps\build_std-f777de1f4bfae218.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\deps\testsuite-2d284e23c2093f9f.exe)
...
test alt_registry::registry_and_path_dep_works ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_manifest_path ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::clean_verbose ... ok
...
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::document_only_lib ... ok
...
test doc::output_not_captured ... ok
test doc::rustdoc_failure_hides_command_line_by_default ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/33798402714/job/100791570677
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:3524 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.44s

     Running tests\build-std\main.rs (target\debug\deps\build_std-a9ee6614510d3c88.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\deps\testsuite-0079075a34d4dd2d.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::clean_verbose ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test collisions::collision_with_root ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_virtual_manifest_one_project ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_help_message ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dep_with_submodule ... ok
test git::dev_deps_with_testing ... ok
test git::different_user_relative_submodules ... ok
test git::dep_with_changed_submodule ... ok
test git::dirty_submodule ... ok
...
test global_cache_tracker::offline_doesnt_auto_gc ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help ... ok
...
test lints::unused_dependencies::unused_dep_lib_bins ... ok
test lints::unused_dependencies::unused_dep_normal_but_explicit_used_dep_dev ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/33798402714/job/100791570686
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:1969 The operation was canceled.
  - annotation notice `.github`:1 "The windows-11-arm label will migrate to use Visual Studio 2026 by default beginning September 21, 2026. For more information see https://github.com/actions/runner-images/issues/14602"
```text
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.63s

     Running tests\build-std\main.rs (target\debug\build\cargo/323c10d16f011015\out\build_std-323c10d16f011015.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/0cafb981e694681e\out\testsuite-0cafb981e694681e.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test cargo_doc::help::case ... ok
test cargo_config::unmerged_toml ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux x86_64 nightly** [cancelled, attempt 1] failed steps ['Clear test output'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/33798402714/job/100791570702
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:23 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.74s

     Running tests/build-std/main.rs (target/debug/build/cargo/f41ea4bbd6304730/out/build_std-f41ea4bbd6304730)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::registry_and_git_dep_works ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::same_project ... ok
test concurrent::one_install_should_be_bad ... ok
... [excerpt truncated] ...
test registry::disallow_network_git ... ok
test registry::deleted_entry ... ok
test registry::differ_only_by_metadata ... ok
test registry::disallow_network_http ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::fetch_downloads_http ... ok
test registry::dl_retry_single ... ok
...
test rename_deps::rename_affects_fingerprint ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::missing_version ... ok
test replace::multiple_specs ... ok
...
test run::print_available_targets_within_virtual_workspace ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::release_works ... ok
test run::run_bins ... ok
...
test rustdoc::rustdoc_json_without_unstable_options ... ok
test rustc_info_cache::rustc_info_cache ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_same_name_documents_lib ... ok
...
test rustup::cargo_install_with_toolchain_source_toolchain_file ... ok
test rustup::custom_calls_other_cargo ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
...
test script::rustc::fence_close_extra_after ... ok
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_mismatch_2 ... ok
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux aarch64 stable, Tests Linux x86_64 beta, Tests Linux x86_64 stable, Tests Windows x86_64 gnu nightly, Tests macOS aarch64 nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-03T20:06:03Z head `69a88681cd`; merged 2026-09-03T20:42:50Z; removed 2026-09-03T20:42:50Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 6, 8 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17436 [in_flight]   — 3 files, no match
- #17436 [landed] 2026-09-03T19:28:31Z fix(git): Make PR dep note cloer to our style guide (#17436) — 3 files, no match

### 20. `rust-lang/cargo#17477@2026-09-15T17:44:25Z`
- PR: https://github.com/rust-lang/cargo/pull/17477 · removed 2026-09-15T17:44:25Z by github-merge-queue · admitted 2026-09-15T17:33:20Z · group head `db0b1df322cf` · base `1a27c0c811e0`
- PR files (1): `src/sources/git/utils.rs`
- head at attempt `cfdd44afa928` (merge-group commit parent); t_ci 2026-09-15T16:01:01Z; head at next event `cfdd44afa928`; next event {'at': '2026-09-15T18:19:50Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-15T18:19:50Z head `cfdd44afa9` → merged
- final: MERGED head `cfdd44afa928` merged 2026-09-15T18:51:32Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/global_cache_tracker.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/lib.rs`, `crates/cargo-test-support/src/paths.rs`, `crates/cargo-test-support/src/registry.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/bin/capture-last-use.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/ssh.rs`
- base delta to merge commit: 4 files
#### Failing jobs
- **CI / Tests Linux aarch64 stable** [cancelled, attempt 1] failed steps ['Fetch smoke test'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35002034010/job/104492493991
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:38 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test context::tests::disables_multiplexing ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.00s

     Running tests/build-std/main.rs (target/debug/deps/build_std-5c6fb8108236dac7)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-1b09d8c82ed89a11)
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
test build::should_not_include_direct_deps_paths_in_rustc_args ... ok
...
test clean::explicit_target_dir_tag_valid ... ok
test clean::clean_verbose ... ok
test clean::different_dir ... ok
test clean::quiet_does_not_show_summary ... ok
test clean_legacy_layout::cargo_clean_simple ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean::package_cleans_all_the_things ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...

   Doc-tests cargo_platform
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.24s; merged doctests compilation took 0.23s
...
test crates/cargo-test-support/src/lib.rs - main_file (line 578) ... ok

test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 1.34s; merged doctests compilation took 1.32s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 573) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.53s; merged doctests compilation took 0.53s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.46s; merged doctests compilation took 0.46s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35002034010/job/104492494038
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:534 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::known_hosts::tests::multiple_errors ... ok
...
test util::logger::tests::run_id_round_trip ... ok
test util::network::retry::git_cli_error_spurious ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::network::retry::retry_after_parsing ... ok
test util::network::retry::default_retry_schedule ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.62s

     Running tests/build-std/main.rs (target/debug/deps/build_std-49713284a43b96aa)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::explicit_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test collisions::collision_with_root ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
... [excerpt truncated] ...
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_credential_macos_keychain
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_credential_wincred
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_platform
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.12s; merged doctests compilation took 0.11s
...
test crates/cargo-test-support/src/registry.rs - registry (line 5) - compile ... ok

test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.44s; merged doctests compilation took 0.43s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 573) ... ok

```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35002034010/job/104492494054
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:3035 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.92s

     Running tests\build-std\main.rs (target\debug\build\cargo/bc46d01eb4db6167\out\build_std-bc46d01eb4db6167.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/6715c2ce6cba2ff0\out\testsuite-6715c2ce6cba2ff0.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test aaa_trigger_cross_compile_disabled_check ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::doc_test_include_file ... ok
...
test freshness_checksum::binary_depinfo_correctly_encoded ... ok
test freshness_checksum::fingerprint_cleaner_does_not_rebuild ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35002034010/job/104492494090
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:4346 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/deps/build_std-b232977032aa6797)

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.79s


...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::index_version_filtering ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::clean_verbose ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::no_deadlock_with_git_dependencies ... ok
...
... [excerpt truncated] ...
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dep_with_scp_like_submodule_url ... ok
test git::dev_deps_with_testing ... ok
test git::different_user_relative_submodules ... ok
test git::dep_with_changed_submodule ... ok
test git::dirty_submodule ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::tracks_sizes ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test help::help ... ok
test help::help_alias ... ok
...
test list_availables::update_list_availables ... ok
test local_registry::depend_on_yanked ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::invalid_dir_bad ... ok
test local_registry::crates_io_registry_url_is_optional ... ok
...
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::v2_format_preserved ... ok
...
test login::login_with_asymmetric_token_on_stdin ... ok
test login::login_with_generate_asymmetric_token ... ok
test login::login_with_differently_sized_token ... ok
test login::login_with_no_cargo_dir ... ok
test login::login_with_token_on_stdin ... ok
...
test messages::deduplicate_errors ... ok
test messages::deduplicate_messages_basic ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_basic ... ok
test metabuild::metabuild_error_both ... ok
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35002034010/job/104492494095
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:3681 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.04s

     Running tests/build-std/main.rs (target/debug/build/cargo/3fe7e3f2c48dcad5/out/build_std-3fe7e3f2c48dcad5)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/7ac9d37983637020/out/testsuite-7ac9d37983637020)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::should_not_include_direct_deps_paths_in_rustc_args ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::clean_spec_reserved ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::bin_private_items_deps ... ok
...
test doc::doc_test_include_file ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_help_message ... ok
...
test freshness_checksum::rebuild_sub_package_then_while_package ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::script_fails_stay_dirty ... ok
...
test git::dep_with_scp_like_submodule_url ... ok
test git::dev_deps_with_testing ... ok
test git::different_user_relative_submodules ... ok
test git::dep_with_changed_submodule ... ok
test git::dirty_submodule ... ok
...
test global_cache_tracker::max_size ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help ... ok
...
test list_availables::update_list_availables ... ok
test local_registry::depend_on_yanked ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::invalid_dir_bad ... ok
test local_registry::interdependent ... ok
...
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::v2_format_preserved ... ok
```
- **CI / Tests Linux x86_64 nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35002034010/job/104492494110
  - annotation failure `.github`:5366 Process completed with exit code 101.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.56s

     Running tests/build-std/main.rs (target/debug/build/cargo/4c24ef2bfa484ecb/out/build_std-4c24ef2bfa484ecb)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/475709b8d1bfaab0/out/testsuite-475709b8d1bfaab0)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::publish_with_transitive_dep ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_relative ... ok
test build::should_not_include_direct_deps_paths_in_rustc_args ... ok
...
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::quiet_does_not_show_summary ... ok
test clean_legacy_layout::cargo_clean_simple ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::same_project ... ok
...
... [excerpt truncated] ...
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test rustup::custom_calls_other_cargo ... ok
test rustup::typical_rustup ... ok
...
test script::rustc::escape_hyphens_nonleading_2 ... ok
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_close_extra_after ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_unclosed_2 ... ok
test script::rustc::fence_unclosed_1 ... ok
...
test ssh::hostname_case_insensitive ... ok
test ssh::known_host_without_port ... ok
test ssh::no_known_host ... FAILED
test ssh::known_host_works ... ok
test ssh::same_key_different_hostname ... ok
test standard_lib::basic ... ok
test standard_lib::cargo_config_injects_compiler_builtins ... ok
...
test standard_lib::check_std ... ok
test standard_lib::depend_same_as_std ... ok
test standard_lib::different_features ... ok
test standard_lib::doc ... ok
test standard_lib::ignores_incremental ... ok
...
test update::update_precise_first_run ... ok
test update::update_recursive ... ok
test update::update_precise_mismatched ... ok
test update::update_precise_git_revisions ... ok
test update::update_recursive_conflicts_with_precise ... ok
...
test workspaces::ws_warn_unused ... ok

failures:

```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux x86_64 beta, Tests Windows aarch64 MSVC nightly, Tests Windows aarch64 MSVC stable, Tests Windows x86_64 MSVC stable, Tests Windows x86_64 gnu nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-15T18:19:50Z head `cfdd44afa9`; removed 2026-09-15T18:51:31Z merged; merged 2026-09-15T18:51:32Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 3, 4 files
artefact matches in base files: none
#### Candidate partners (1: landed in (t_ci, group creation] + in flight ahead)
- #17476 [landed] 2026-09-15T16:27:32Z fix(trim-paths)!: unremap file in one JSON doc (#17476) — 4 files, no match

### 21. `rust-lang/cargo#17457@2026-09-20T02:42:51Z`
- PR: https://github.com/rust-lang/cargo/pull/17457 · removed 2026-09-20T02:42:51Z by github-merge-queue · admitted 2026-09-20T02:06:40Z · group head `14a74d528132` · base `14a4cea605f6`
- PR files (8): `src/compiler/mod.rs`, `src/diagnostics/mod.rs`, `src/diagnostics/rules/mod.rs`, `src/diagnostics/rules/mostly_unused_hint.rs`, `src/workspace/profiles.rs`, `tests/testsuite/hints.rs`, `tests/testsuite/lints/blanket_hint_mostly_unused.rs`, `tests/testsuite/profile_settings.rs`
- head at attempt `0821f371c1d2` (merge-group commit parent); t_ci 2026-09-19T14:49:46Z; head at next event `0821f371c1d2`; next event {'at': '2026-09-20T02:55:37Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-20T02:55:37Z head `0821f371c1` → merged
- final: MERGED head `0821f371c1d2` merged 2026-09-20T03:33:25Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`
- base delta to merge commit: 4 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35483122574/job/106004402712
  - annotation failure `.github`:36 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

...
Cleaning old directories...
Downloading linkchecker source...
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100   278  100   278    0     0   4917      0 --:--:-- --:--:-- --:--:--  4964
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100   278  100   278    0     0   4071      0 --:--:-- --:--:-- --:--:--  4088
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

...
 INFO HTML book written to `/home/runner/work/cargo/cargo/target/../doc/book/book`
Running linkchecker on "linkcheck"...
error: invalid key-value pair, expected key
 --> linkchecker/Cargo.toml:1:1
  |
1 | {"message":"API rate limit exceeded for 64.236.169.4. (But here's the good news: Authenticated requests get a higher rate limit. Chec...
  | ^
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35483122574/job/106008415878
  - annotation failure `.github`:159 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Spell Check with Typos=success, Spell Check with Typos=success, Spell Check with Typos=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux aarch64 stable=success, Tests Linux aarch64 stable=success, Tests Linux aarch64 stable=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Linux x86_64 stable=success, Tests Linux x86_64 stable=success, Tests Linux x86_64 stable=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows aarch64 MSVC stable=success, Tests Windows aarch64 MSVC stable=success, Tests Windows aarch64 MSVC stable=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests Windows x86_64 gnu nightly=success, Tests Windows x86_64 gnu nightly=success, Tests Windows x86_64 gnu nightly=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Tests macOS aarch64 stable=success, Tests macOS aarch64 stable=success, Tests macOS aarch64 stable=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-20T02:55:37Z head `0821f371c1`; removed 2026-09-20T03:33:24Z merged; merged 2026-09-20T03:33:25Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 59, 87 files
artefact matches in base files: `Cargo.toml`
#### Candidate partners (4: landed in (t_ci, group creation] + in flight ahead)
- #17490 [in_flight]   — 23 files, no match
- #17464 [in_flight]   — 17 files, no match
- #17464 [landed] 2026-09-20T02:04:02Z fix(prerelease): preserve locked prerelease deps (#17464) — 17 files, no match
- #17490 [landed] 2026-09-20T02:04:23Z refactor(context): Split config keys in code, not at runtime (#17490) — 23 files, no match

### 22. `rust-lang/cargo#17497@2026-09-21T16:30:05Z`
- PR: https://github.com/rust-lang/cargo/pull/17497 · removed 2026-09-21T16:30:05Z by github-merge-queue · admitted 2026-09-21T16:19:17Z · group head `6d5965b3a08b` · base `1248d998d607`
- PR files (4): `doc/book/src/reference/unstable.md`, `src/workspace/features.rs`, `tests/testsuite/builtin_dep.rs`, `tests/testsuite/main.rs`
- head at attempt `d6e29ea0115b` (merge-group commit parent); t_ci 2026-09-21T15:45:38Z; head at next event `d6e29ea0115b`; next event {'at': '2026-09-21T18:30:26Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-09-21T18:30:26Z head `d6e29ea011` → merged
- final: MERGED head `d6e29ea0115b` merged 2026-09-21T19:04:42Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/global_cache_tracker.rs`, `benches/workspace_initialization.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/lib.rs`, `crates/cargo-test-support/src/paths.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/bin/capture-last-use.rs`, `tests/build-std/main.rs`, `tests/testsuite/git.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35624870268/job/106416661781
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:2756 The operation was canceled.
  - annotation notice `.github`:1 "The windows-11-arm label will migrate to use Visual Studio 2026 by default beginning September 21, 2026. For more information see https://github.com/actions/runner-images/issues/14602"
```text
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.47s

     Running tests\build-std\main.rs (target\debug\deps\build_std-00feac36f65c464a.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\deps\testsuite-e7d3847ac5d5229e.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_manifest_path ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_virtual_manifest_one_project ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::document_only_lib ... ok
...
test features2::build_script_runtime_features ... ok
test features2::dep_with_optional_host_deps_activated ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux aarch64 nightly** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35624870268/job/106416661790
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:205 The operation was canceled.
```text

Get:1 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:2 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [429 kB]
Get:3 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [478 kB]
Hit:4 http://ports.ubuntu.com/ubuntu-ports noble InRelease
...
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.83s

     Running tests/build-std/main.rs (target/debug/build/cargo/b871a06b634d6c86/out/build_std-b871a06b634d6c86)
...
     Running tests/testsuite/main.rs (target/debug/build/cargo/3c657c342a1c9418/out/testsuite-3c657c342a1c9418)

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
... [excerpt truncated] ...

all doctests ran in 0.52s; merged doctests compilation took 0.52s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.46s; merged doctests compilation took 0.45s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
test crates/crates-io/lib.rs - Registry<T>::new_handle (line 216) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.35s; merged doctests compilation took 0.35s
...
test crates/home/src/lib.rs - cargo_home (line 70) ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.24s; merged doctests compilation took 0.24s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests rustfix
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

##[group]Run cargo test -p build-rs -F unstable
...
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35624870268/job/106416661913
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:534 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Get:30 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted amd64 Packages [1480 kB]
Get:31 http://azure.archive.ubuntu.com/ubuntu noble-security/restricted Translation-en [340 kB]
Get:33 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [429 kB]
Get:34 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [478 kB]
Get:32 http://azure.archive.ubuntu.com/ubuntu noble-security/multiverse Translation-en [11.3 kB]
...
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.85s

     Running tests/build-std/main.rs (target/debug/deps/build_std-25e0fc001cc0673e)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
... [excerpt truncated] ...
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_credential_macos_keychain
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_credential_wincred
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_platform
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.12s; merged doctests compilation took 0.12s
...
test crates/cargo-test-support/src/lib.rs - t (line 70) ... ok

test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.43s; merged doctests compilation took 0.42s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 573) ... ok

```
- **CI / Tests Linux aarch64 stable** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35624870268/job/106416661936
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:90 The operation was canceled.
```text
Get:1 https://packages.microsoft.com/ubuntu/24.04/prod noble InRelease [3600 B]
Get:2 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [478 kB]
Get:3 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [429 kB]
Hit:4 http://ports.ubuntu.com/ubuntu-ports noble InRelease
Get:5 http://ports.ubuntu.com/ubuntu-ports noble-updates InRelease [126 kB]
...
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test context::tests::disables_multiplexing ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.66s

     Running tests/build-std/main.rs (target/debug/deps/build_std-d833184dd0f39b77)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
...
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::lto_build ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::explicit_target_dir_tag_valid ... ok
test clean::clean_verbose ... ok
test clean::different_dir ... ok
test clean::quiet_does_not_show_summary ... ok
test clean_legacy_layout::cargo_clean_simple ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test collisions::collision_with_root ... ok
test concurrent::debug_release_ok ... ok
... [excerpt truncated] ...

   Doc-tests cargo_platform
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.22s; merged doctests compilation took 0.22s
...
test crates/cargo-test-support/src/paths.rs - paths::get_lib_filename (line 406) ... ok

test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 1.34s; merged doctests compilation took 1.32s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 573) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.57s; merged doctests compilation took 0.56s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.53s; merged doctests compilation took 0.52s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35624870268/job/106416662085
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:3380 The operation was canceled.
```text
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::utils::test::git_version_empty ... ok
test sources::git::utils::test::git_version_version ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/deps/build_std-de6c5c123150bdc1)

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.80s


...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-5ea07991a039daf1)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::clean_verbose ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_virtual_manifest_one_project ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_help_message ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dep_with_submodule ... ok
test git::dev_deps_with_testing ... ok
test git::different_user_relative_submodules ... ok
test git::dep_with_changed_submodule ... ok
test git::dirty_submodule ... ok
...
test global_cache_tracker::max_size ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help ... ok
...
test install::test_install_git_cannot_be_a_base_url ... ok
test install::toolchain ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Linux x86_64 beta** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/35624870268/job/106416662096
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:91 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Get:5 http://azure.archive.ubuntu.com/ubuntu noble-security InRelease [126 kB]
Get:7 https://dl.google.com/linux/chrome-stable/deb stable InRelease [2548 B]
Get:8 https://packages.microsoft.com/ubuntu/24.04/prod noble/main arm64 Packages [429 kB]
Get:9 https://packages.microsoft.com/ubuntu/24.04/prod noble/main amd64 Packages [478 kB]
Get:10 http://azure.archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages [1283 kB]
...
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.59s

     Running tests/build-std/main.rs (target/debug/deps/build_std-02936975b1899c2b)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-33f4200e3a93ad9c)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_triple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
...
test clean_legacy_layout::env_target_dir_tag_not_present ... ok
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean::package_cleans_all_the_things ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
...
test concurrent::debug_release_ok ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::git_same_branch_different_revs ... ok
... [excerpt truncated] ...

   Doc-tests cargo_platform
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_support
...
test crates/cargo-test-support/src/lib.rs - t (line 70) ... ok

test result: ok. 19 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.35s; merged doctests compilation took 0.34s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 573) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.18s; merged doctests compilation took 0.18s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.17s; merged doctests compilation took 0.17s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
```
- … 7 more failing jobs: Tests Linux x86_64 nightly, Tests Windows aarch64 MSVC nightly, Tests Windows x86_64 MSVC nightly, Tests Windows x86_64 MSVC stable, Tests Windows x86_64 gnu nightly, Tests macOS aarch64 nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-09-21T18:30:26Z head `d6e29ea011`; removed 2026-09-21T19:04:41Z merged; merged 2026-09-21T19:04:42Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 1 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 23. `rust-lang/cargo#17547@2026-10-02T14:33:08Z`
- PR: https://github.com/rust-lang/cargo/pull/17547 · removed 2026-10-02T14:33:08Z by github-merge-queue · admitted 2026-10-02T13:58:00Z · group head `21b37dcd3bf9` · base `4f1cb5d5cb05`
- PR files (4): `crates/cargo-test-support/src/paths.rs`, `tests/testsuite/global_cache_tracker.rs`, `tests/testsuite/install.rs`, `tests/testsuite/registry.rs`
- head at attempt `0bbd7654270f` (merge-group commit parent); t_ci 2026-10-02T13:16:11Z; head at next event `0bbd7654270f`; next event {'at': '2026-10-02T14:34:41Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-02T14:34:41Z head `0bbd765427` → merged
- final: MERGED head `0bbd7654270f` merged 2026-10-02T15:06:20Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `crates/resolver-tests/tests/proptests.rs`, `lib.rs`, `main.rs`, `src/resolver/types.rs`, `tests/proptests.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / resolver** [failure, attempt 1] failed steps ['Run cargo test -p resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/37016600956/job/110868887253
  - annotation failure `.github`:865 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test tests::meta_test_multiple_versions_strategy ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.57s

     Running tests/proptests.rs (target/debug/deps/proptests-7f8cc102fa1284a5)

running 5 tests
test prop_limited_independence_of_irrelevant_alternatives ... FAILED
test prop_direct_minimum_version_error_implications ... ok
test prop_minimum_version_errors_the_same ... ok
test prop_removing_a_dep_cant_break ... FAILED
test prop_passes_validation ... ok

failures:

---- prop_limited_independence_of_irrelevant_alternatives stdout ----
proptest: FileFailurePersistence::SourceParallel set, but failed to find lib.rs or main.rs

thread 'prop_limited_independence_of_irrelevant_alternatives' (8053) panicked at src/resolver/types.rs:71:13:
got to 50_000 ticks in 6.767857089s
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
Part used before drop: vec![pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "19.13.5")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "18.0.4")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.6.3")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.3.3") => [dep("bad"),]),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "16.5.7")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "15.19.11")),pkg!(("vZu5-y43_N_2-_-jQF_Ka
proptest: FileFailurePersistence::SourceParallel set, but failed to find lib.rs or main.rs
proptest: Saving this and future failures in /home/runner/work/cargo/cargo/crates/resolver-tests/tests/proptests.proptest-regressions
proptest: If this test was run on a CI system, you may wish to add the following line to your copy of the file. (You may need to create it.)
cc 498778fe21796465aaedf6f4101eeca9a84f6401577614b03402c263401133a7

thread 'prop_limited_independence_of_irrelevant_alternatives' (8053) panicked at crates/resolver-tests/tests/proptests.rs:22:1:
Test failed: got to 50_000 ticks in 6.767857089s.
minimal failing input: PrettyPrintRegistry(input) = vec![pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "19.13.5")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "18.0.4")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.6.3")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.3.3") => [dep("bad"),]),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "16.5.7")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "15.19.11"))
    Index(
...

---- prop_removing_a_dep_cant_break stdout ----
proptest: FileFailurePersistence::SourceParallel set, but failed to find lib.rs or main.rs

thread 'prop_removing_a_dep_cant_break' (8058) panicked at src/resolver/types.rs:71:13:
got to 50_000 ticks in 3.542425423s
Part used before drop: vec![pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "19.13.5")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "18.0.4")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.6.3")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.3.3") => [dep("bad"),]),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "16.5.7")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "15.19.11")),pkg!(("vZu5-y43_N_2-_-jQF_Ka

thread 'prop_removing_a_dep_cant_break' (8058) panicked at crates/resolver-tests/tests/proptests.rs:22:1:
Test failed: got to 50_000 ticks in 3.542425423s.
minimal failing input: PrettyPrintRegistry(input) = vec![pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "19.13.5")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "18.0.4")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.6.3")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "17.3.3") => [dep("bad"),]),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "16.5.7")),pkg!(("vZu5-y43_N_2-_-jQF_Ka4b_P-DwxQo8_", "15.19.11"))
    (
...


error: test failed, to rerun pass `-p resolver-tests --test proptests`

failures:
    prop_limited_independence_of_irrelevant_alternatives
    prop_removing_a_dep_cant_break

test result: FAILED. 3 passed; 2 failed; 0 ignored; 0 measured; 0 filtered out; finished in 28.74s

##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/37016600956/job/110882378302
  - annotation failure `.github`:159 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-02T14:34:41Z head `0bbd765427`; removed 2026-10-02T15:06:19Z merged; merged 2026-10-02T15:06:20Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 1 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17546 [in_flight]   — 1 files, no match
- #17546 [landed] 2026-10-02T13:41:10Z docs(guide): Give an example of checking for stale lockfile (#17546) — 1 files, no match

### 24. `rust-lang/cargo#17548@2026-10-05T19:55:27Z`
- PR: https://github.com/rust-lang/cargo/pull/17548 · removed 2026-10-05T19:55:27Z by github-merge-queue · admitted 2026-10-05T19:38:51Z · group head `2da83db9adad` · base `bb2126cffae4`
- PR files (1): `crates/cargo-util-schemas/src/core/package_id_spec.rs`
- head at attempt `0ea9345f9e2b` (merge-group commit parent); t_ci 2026-10-05T07:01:56Z; head at next event `0ea9345f9e2b`; next event {'at': '2026-10-05T21:02:35Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-05T21:02:35Z head `0ea9345f9e` → failed_checks; 2026-10-06T05:17:40Z head `0ea9345f9e` → merged
- final: MERGED head `0ea9345f9e2b` merged 2026-10-06T05:51:45Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `tests/build-std/main.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37364781417/job/111947238708
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37364781417/job/111947238798
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
- **CI / check-version-bump** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37364781417/job/111947238818
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37364781417/job/111947238820
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
- **CI / build_std** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37364781417/job/111947238824
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37364781417/job/111947238920
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
- … 13 more failing jobs: Tests Linux aarch64 nightly, Tests Linux aarch64 stable, Tests Linux x86_64 beta, Tests Linux x86_64 nightly, Tests Windows x86_64 MSVC nightly, Tests Windows x86_64 MSVC stable, Tests macOS aarch64 nightly, Tests macOS aarch64 stable, Timing HTML report, conclusion, msrv, resolver, rustfmt
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-05T21:02:35Z head `0ea9345f9e`; removed 2026-10-05T21:56:52Z failed_checks; added 2026-10-06T05:17:40Z head `0ea9345f9e`; merged 2026-10-06T05:51:45Z; removed 2026-10-06T05:51:45Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 25. `rust-lang/cargo#17548@2026-10-05T21:56:52Z`
- PR: https://github.com/rust-lang/cargo/pull/17548 · removed 2026-10-05T21:56:52Z by github-merge-queue · admitted 2026-10-05T21:02:35Z · group head `42ad2823f455` · base `bb2126cffae4`
- PR files (1): `crates/cargo-util-schemas/src/core/package_id_spec.rs`
- head at attempt `0ea9345f9e2b` (merge-group commit parent); t_ci 2026-10-05T07:01:56Z; head at next event `0ea9345f9e2b`; next event {'at': '2026-10-06T05:17:40Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-06T05:17:40Z head `0ea9345f9e` → merged
- final: MERGED head `0ea9345f9e2b` merged 2026-10-06T05:51:45Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: none
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / build_std** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37373468814/job/111976102938
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37373468814/job/111976103042
  - annotation failure `.github`:1 The hosted runner lost communication with the server. Anything in your workflow that terminates the runner process, starves it for CPU/Memory, or blocks its network access can cause this error.
- **CI / check-version-bump** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37373468814/job/111976103096
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/37373468814/job/111976103396
  - annotation failure `.github`:1 The job was not acquired by Runner of type hosted even after multiple attempts
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/37373468814/job/111996372222
  - annotation failure `.github`:159 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-06T05:17:40Z head `0ea9345f9e`; merged 2026-10-06T05:51:45Z; removed 2026-10-06T05:51:45Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 26. `rust-lang/cargo#17580@2026-10-12T01:18:08Z`
- PR: https://github.com/rust-lang/cargo/pull/17580 · removed 2026-10-12T01:18:08Z by github-merge-queue · admitted 2026-10-12T01:09:14Z · group head `cb802494846e` · base `1ef25ea3d391`
- PR files (1): `.github/PULL_REQUEST_TEMPLATE.md`
- head at attempt `1e835217b5e0` (merge-group commit parent); t_ci 2026-10-12T00:11:51Z; head at next event `1e835217b5e0`; next event {'at': '2026-10-12T02:42:46Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-12T02:42:46Z head `1e835217b5` → merged
- final: MERGED head `1e835217b5e0` merged 2026-10-12T03:21:07Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/paths.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/ssh.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Linux x86_64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924266
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:4931 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.87s

     Running tests/build-std/main.rs (target/debug/build/cargo/fce602886f906a68/out/build_std-fce602886f906a68)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::clean_verbose ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
...
test concurrent::debug_release_ok ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
... [excerpt truncated] ...
test package::registry_not_inferred_because_of_multiple_options ... ok
...
test package::workspace_with_local_and_remote_deps ... ok
test package::workspace_with_local_deps_list ... ok
test package::workspace_with_local_deps_index_mismatch ... ok
test package::workspace_with_local_deps_alternative_index ... ok
test package::workspace_with_local_deps ... ok
...
test patch::can_update_with_alt_reg ... ok
test patch::from_manifest_empty ... ok
test patch::mismatched_version ... ok
test patch::mismatched_version_from_cli_config ... ok
test patch::mismatched_version2 ... ok
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::new_minor ... ok
...
test patch::patch_same_version ... ok
test patch::patch_in_virtual ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git ... ok
test patch::patch_walks_backwards ... ok
...
test path::base_without_path ... ok
test patch::unused_git ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test path::cargo_compile_with_root_dev_deps ... ok
test path::cargo_compile_with_root_dev_deps_with_testing ... ok
...
test registry::disallow_network_git ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::rename_twice ... ok
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924436
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:1791 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.62s

     Running tests\build-std\main.rs (target\debug\build\cargo/b82bd5432494588f\out\build_std-b82bd5432494588f.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/2c6f2e2e90caab9a\out\testsuite-2c6f2e2e90caab9a.exe)
...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::registry_and_git_dep_works ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::warn_for_unused_fields ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test cargo_add::optional::case ... ok
test cargo_add::overwrite_features::case ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924466
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:4339 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.89s

     Running tests/build-std/main.rs (target/debug/deps/build_std-e2200bb9a289d19f)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-b220618f84d0da98)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test clean::clean_verbose ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dev_deps_with_testing ... ok
test git::dirty_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::dep_with_changed_submodule ... ok
test git::dont_require_submodules_are_checked_out ... ok
...
test global_cache_tracker::max_size ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help ... ok
...
test list_availables::test_list_availables ... ok
test local_registry::depend_on_yanked ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::interdependent ... ok
...
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::v2_format_preserved ... ok
...
test login::default_registry_configured ... ok
test login::empty_login_token ... ok
test login::login_with_differently_sized_token ... ok
test login::invalid_login_token ... ok
test login::login_with_no_cargo_dir ... ok
...
test messages::deduplicate_errors ... ok
test messages::deduplicate_messages_basic ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_basic ... ok
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924504
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:3007 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.91s

     Running tests/build-std/main.rs (target/debug/build/cargo/7b241308fc102080/out/build_std-7b241308fc102080)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_direct_deps_paths_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::clean_verbose ... ok
test clean::doc_with_package_selection ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::simple_install ... ok
test doc::bin_private_items ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items_deps ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::document_only_lib ... ok
...
test freshness::reuse_workspace_lib ... ok
test freshness::same_build_dir_cached_packages ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924513
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_beta_ubuntu-" failed
  - annotation failure `.github`:5194 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.02s

     Running tests/build-std/main.rs (target/debug/deps/build_std-8867ad83ee43e117)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-5cc621e5ddc38a7d)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::explicit_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::env_target_dir_tag_not_present ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
... [excerpt truncated] ...
test patch::multipatch ... ok
test patch::new_minor ... ok
...
test patch::patch_older ... ok
test patch::patch_same_version ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_in_virtual ... ok
test patch::patch_to_git ... ok
...
test patch::unused_git ... ok
test path::base_without_path ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test path::cargo_compile_with_root_dev_deps ... ok
test path::cargo_compile_with_root_dev_deps_with_testing ... ok
...
test registry::disallow_network_http ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_with_dash ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::print_available_targets_within_virtual_workspace ... ok
test run::run_bins ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
```
- **CI / Tests Linux x86_64 beta** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924526
  - annotation failure `.github`:5361 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 185 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.43s

     Running tests/build-std/main.rs (target/debug/build/cargo/3a43de4c074e6789/out/build_std-3a43de4c074e6789)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/cda5f19ce6188e99/out/testsuite-cda5f19ce6188e99)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::clean_verbose ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
...
test concurrent::debug_release_ok ... ok
test compile_time_deps::proc_macro_dep ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::simple_install ... ok
... [excerpt truncated] ...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
test standard_lib::check_std ... ignored, requires nightly
test standard_lib::depend_same_as_std ... ignored, requires nightly
test standard_lib::different_features ... ignored, requires nightly
test standard_lib::doc ... ignored, requires nightly
test standard_lib::doctest ... ignored, requires nightly
...
test test::bench_without_name ... ok
test test::almost_cyclic_but_not_quite ... ok
test ssh::same_key_different_hostname ... ok
test test::bin_env_for_test ... ok
test test::bin_is_preserved ... ok
...
test test::bin_does_not_rebuild_tests ... ok
test test::can_not_mix_doc_tests_and_regular_tests ... ok
test ssh::ssh_key_in_config ... FAILED
test test::cargo_test_doctest_xcompile_ignores ... ok
test test::cargo_doc_test_quiet ... ok
...
test update::update_precise_build_metadata ... ok
test update::update_precise_first_run ... ok
test update::update_precise_mismatched ... ok
test update::update_recursive ... ok
test update::update_precise_git_revisions ... ok
...
test yank::inline_version ... ok

failures:

---- ssh::ssh_key_in_config stdout ----
...
running `/home/runner/work/cargo/cargo/target/debug/cargo fetch`
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux aarch64 stable, Tests Windows aarch64 MSVC stable, Tests Windows x86_64 MSVC nightly, Tests Windows x86_64 MSVC stable, Tests Windows x86_64 gnu nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-12T02:42:46Z head `1e835217b5`; merged 2026-10-12T03:21:07Z; removed 2026-10-12T03:21:07Z merged
#### Comments (removal → next admission or +7 d)
- 2026-10-12T02:42:42Z **Muscraft** (MEMBER): The [failed status check](https://github.com/rust-lang/cargo/actions/runs/38190792484/job/114622924526) appears to be caused by something transient? I am gonna re-queue this
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 27. `rust-lang/cargo#17625@2026-10-23T12:08:36Z`
- PR: https://github.com/rust-lang/cargo/pull/17625 · removed 2026-10-23T12:08:36Z by github-merge-queue · admitted 2026-10-23T12:03:04Z · group head `50d4eb6bf61a` · base `07999b69c031`
- PR files (3): `src/diagnostics/rules/unused_dependencies.rs`, `tests/testsuite/lints/unused_dependencies.rs`, `tests/testsuite/warning_override.rs`
- head at attempt `a528d8f819c1` (merge-group commit parent); t_ci 2026-10-23T04:49:07Z; head at next event `a528d8f819c1`; next event {'at': '2026-10-23T14:08:28Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-23T14:08:28Z head `a528d8f819` → merged
- final: MERGED head `a528d8f819c1` merged 2026-10-23T14:43:04Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `config.json`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests macOS aarch64 nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/39950478887/job/120403429106
  - annotation failure `.github`:48 Process completed with exit code 101.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
##[endgroup]
    Updating crates.io index
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (3 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (2 tries remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
warning: spurious network error (1 try remaining): [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
error: failed to get `unicode-ident` as a dependency of package `build-rs v0.3.7 (/Users/runner/work/cargo/cargo/crates/build-rs)`

Caused by:
  failed to load source for dependency `unicode-ident`

Caused by:
...

Caused by:
  download of config.json failed

Caused by:
  [6] Couldn't resolve host name (Could not resolve host: index.crates.io)
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/39950478887/job/120403429125
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:531 The operation was canceled.
```text
   Compiling gix-filter v0.34.0
   Compiling ignore v0.4.26
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/39950478887/job/120403429149
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:370 The operation was canceled.
```text
   Compiling gix-utils v0.3.6
   Compiling scopeguard v1.2.0
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/39950478887/job/120403429244
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:658 The operation was canceled.
```text
   Compiling snapbox v1.2.2
   Compiling cargo-test-macro v0.4.16 (D:\a\cargo\cargo\crates\cargo-test-macro)
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/39950478887/job/120403429343
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:570 The operation was canceled.
```text
   Compiling toml v1.1.5+spec-1.1.0
   Compiling tracing-log v0.2.0
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/39950478887/job/120403429382
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:2181 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 186 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.56s

     Running tests/build-std/main.rs (target/debug/build/cargo/6c92092fe944c8d3/out/build_std-6c92092fe944c8d3)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/eeb7552b6a4bbd55/out/testsuite-eeb7552b6a4bbd55)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test cargo_tree::deps::duplicates_with_target ... ok
test cargo_tree::deps::dev_dep_feature ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- … 7 more failing jobs: Tests Linux aarch64 stable, Tests Linux x86_64 beta, Tests Linux x86_64 nightly, Tests Linux x86_64 stable, Tests Windows x86_64 gnu nightly, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17578: CI | Tests macOS aarch64 nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-23T14:08:28Z head `a528d8f819`; removed 2026-10-23T14:43:03Z merged; merged 2026-10-23T14:43:04Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 39, 43 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 28. `rust-lang/cargo#17644@2026-10-26T18:55:21Z`
- PR: https://github.com/rust-lang/cargo/pull/17644 · removed 2026-10-26T18:55:21Z by github-merge-queue · admitted 2026-10-26T18:24:33Z · group head `4d48d1c3fe57` · base `b57863321f8d`
- PR files (3): `doc/book/src/guide/cargo-toml-vs-cargo-lock.md`, `doc/book/src/reference/manifest.md`, `doc/book/src/reference/resolver.md`
- head at attempt `a2530ed8f2d0` (merge-group commit parent); t_ci 2026-10-26T17:43:46Z; head at next event `a2530ed8f2d0`; next event {'at': '2026-10-26T19:00:16Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-26T19:00:16Z head `a2530ed8f2` → failed_checks; 2026-10-26T22:55:00Z head `a2530ed8f2` → merged
- final: MERGED head `a2530ed8f2d0` merged 2026-10-26T23:29:02Z
- facts: runs found True; bad run conclusions ['cancelled', 'failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `linkcheck.sh`
- base delta to merge commit: 1 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40377504907/job/121764479897
  - annotation failure `.github`:11 Process completed with exit code 2.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

...
  MDBOOK_VERSION: 0.5.1
##[endgroup]
linkcheck.sh: 1: 429:: not found
linkcheck.sh: 2: Syntax error: "(" unexpected
##[error]Process completed with exit code 2.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40377504907/job/121780280977
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
- **CI / docs** [cancelled, attempt 2] failed steps ['Ensure intradoc links are valid'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40377504907/job/121783110955
  - annotation failure `.github`:1 Canceling since a higher priority waiting request for CI-refs/heads/gh-readonly-queue/master/pr-17644-b57863321f8d0a0f76fcf9ad636b6e39b024d0c0 exists
  - annotation failure `.github`:496 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
    Checking gix-negotiate v0.38.0
    Checking bitmaps v2.1.0
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [cancelled, attempt 2] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/40377504907/job/121783959250
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-26T19:00:16Z head `a2530ed8f2`; removed 2026-10-26T19:37:13Z failed_checks; added 2026-10-26T22:55:00Z head `a2530ed8f2`; merged 2026-10-26T23:29:02Z; removed 2026-10-26T23:29:02Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 29. `rust-lang/cargo#17644@2026-10-26T19:37:13Z`
- PR: https://github.com/rust-lang/cargo/pull/17644 · removed 2026-10-26T19:37:13Z by github-merge-queue · admitted 2026-10-26T19:00:16Z · group head `78cc03041885` · base `b57863321f8d`
- PR files (3): `doc/book/src/guide/cargo-toml-vs-cargo-lock.md`, `doc/book/src/reference/manifest.md`, `doc/book/src/reference/resolver.md`
- head at attempt `a2530ed8f2d0` (merge-group commit parent); t_ci 2026-10-26T17:43:46Z; head at next event `a2530ed8f2d0`; next event {'at': '2026-10-26T22:55:00Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-26T22:55:00Z head `a2530ed8f2` → merged
- final: MERGED head `a2530ed8f2d0` merged 2026-10-26T23:29:02Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `linkcheck.sh`
- base delta to merge commit: 1 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40382834687/job/121783962199
  - annotation failure `.github`:11 Process completed with exit code 2.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

...
  MDBOOK_VERSION: 0.5.1
##[endgroup]
linkcheck.sh: 1: 429:: not found
linkcheck.sh: 2: Syntax error: "(" unexpected
##[error]Process completed with exit code 2.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40382834687/job/121802232956
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-26T22:55:00Z head `a2530ed8f2`; merged 2026-10-26T23:29:02Z; removed 2026-10-26T23:29:02Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 30. `rust-lang/cargo#17663@2026-10-30T00:28:39Z`
- PR: https://github.com/rust-lang/cargo/pull/17663 · removed 2026-10-30T00:28:39Z by github-merge-queue · admitted 2026-10-30T00:23:05Z · group head `38d9048c521b` · base `06413ecf8cd3`
- PR files (1): `doc/book/src/reference/specifying-dependencies.md`
- head at attempt `f86b707c77cf` (merge-group commit parent); t_ci 2026-10-29T21:46:00Z; head at next event `f86b707c77cf`; next event {'at': '2026-10-30T01:13:36Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-30T01:13:36Z head `f86b707c77` → failed_checks; 2026-10-30T12:24:11Z head `f86b707c77` → merged
- final: MERGED head `f86b707c77cf` merged 2026-10-30T13:00:31Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `tests/build-std/main.rs`, `tests/testsuite/global_cache_tracker.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 3 files
#### Failing jobs
- **CI / Tests Linux aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40979375826/job/123815292993
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_stable_maco" failed
  - annotation failure `.github`:1181 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::utils::test::git_version_empty ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.75s

     Running tests/build-std/main.rs (target/debug/deps/build_std-facbcf6b7c0bcc4e)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-0934dd926c1d8cef)
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::build_all_exclude_broken_glob ... ok
test build::bad_platform_specific_dependency ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40979375826/job/123815293014
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_stable_maco" failed
  - annotation failure `.github`:491 The operation was canceled.
```text
   Compiling url v2.5.8
   Compiling gix-pathspec v0.22.1
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40979375826/job/123815293090
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_stable_maco" failed
  - annotation failure `.github`:628 The operation was canceled.
```text
   Compiling hmac v0.13.0
   Compiling rustfix v0.9.8 (C:\a\cargo\cargo\crates\rustfix)
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40979375826/job/123815293100
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_stable_maco" failed
  - annotation failure `.github`:1304 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.89s

     Running tests/build-std/main.rs (target/debug/deps/build_std-273d5775d7fa7980)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::inferred_bins_duplicate_name ... ok
test build::incremental_config ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40979375826/job/123815293101
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_stable_maco" failed
  - annotation failure `.github`:415 The operation was canceled.
```text
   Compiling gix-object v0.66.1
   Compiling zerovec v0.11.6
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40979375826/job/123815293153
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_stable_maco" failed
  - annotation failure `.github`:647 The operation was canceled.
```text
   Compiling cargo-test-macro v0.4.16 (D:\a\cargo\cargo\crates\cargo-test-macro)
   Compiling snapbox v1.2.2
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux x86_64 beta, Tests Linux x86_64 nightly, Tests Windows aarch64 MSVC nightly, Tests macOS aarch64 nightly, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Spell Check with Typos=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=cancelled, Tests Linux aarch64 nightly=cancelled, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=cancelled, Tests Linux aarch64 stable=cancelled, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=cancelled, Tests Linux x86_64 beta=cancelled, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=cancelled, Tests Linux x86_64 nightly=cancelled, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=cancelled, Tests Linux x86_64 stable=cancelled, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=cancelled, Tests Windows aarch64 MSVC nightly=cancelled, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=cancelled, Tests Windows aarch64 MSVC stable=cancelled, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=cancelled, Tests Windows x86_64 MSVC nightly=cancelled, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=cancelled, Tests Windows x86_64 MSVC stable=cancelled, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=cancelled, Tests Windows x86_64 gnu nightly=cancelled, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=cancelled, Tests macOS aarch64 nightly=cancelled, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=failure, Tests macOS aarch64 stable=success, Tests macOS aarch64 stable=success, Timing HTML report=success, Timing HTML report=success, Timing HTML report=success, build_std=success, build_std=success, build_std=success, check-version-bump=success, check-version-bump=success, check-version-bump=success, conclusion=failure, conclusion=failure, conclusion=success, docs=success, docs=success, docs=success, lint-docs=success, lint-docs=success, lint-docs=success, lockfile=success, lockfile=success, lockfile=success, msrv=success, msrv=success, msrv=success, resolver=success, resolver=success, resolver=success, rustfmt=success, rustfmt=success, rustfmt=success, schema=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-30T01:13:36Z head `f86b707c77`; removed 2026-10-30T01:19:09Z failed_checks; added 2026-10-30T12:24:11Z head `f86b707c77`; removed 2026-10-30T13:00:30Z merged; merged 2026-10-30T13:00:31Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 31. `rust-lang/cargo#17663@2026-10-30T01:19:09Z`
- PR: https://github.com/rust-lang/cargo/pull/17663 · removed 2026-10-30T01:19:09Z by github-merge-queue · admitted 2026-10-30T01:13:36Z · group head `0f39512b1b84` · base `e2986626c384`
- PR files (1): `doc/book/src/reference/specifying-dependencies.md`
- head at attempt `f86b707c77cf` (merge-group commit parent); t_ci 2026-10-29T21:46:00Z; head at next event `f86b707c77cf`; next event {'at': '2026-10-30T12:24:11Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-10-30T12:24:11Z head `f86b707c77` → merged
- final: MERGED head `f86b707c77cf` merged 2026-10-30T13:00:31Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `tests/build-std/main.rs`, `tests/testsuite/global_cache_tracker.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 2 files
#### Failing jobs
- **CI / Clippy macOS aarch64** [failure, attempt 1] failed steps ['Run cargo clippy --workspace --all-targets --no-deps --keep-going'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40984580202/job/123832493458
  - annotation failure `.github`:836 Process completed with exit code 101.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
    Checking xtask-bump-check v0.0.0 (/Users/runner/work/cargo/cargo/crates/xtask-bump-check)
    Checking xtask-lint-docs v0.1.0 (/Users/runner/work/cargo/cargo/crates/xtask-lint-docs)
error: custom attribute panicked
    --> tests/testsuite/global_cache_tracker.rs:1966:1
     |
...
     | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     |
     = help: message: expected command `/Users/runner/.cargo/bin/cargo` to be somewhere in PATH: No such file or directory (os error 2)

error: custom attribute panicked
    --> tests/testsuite/global_cache_tracker.rs:2051:1
     |
...
     | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     |
     = help: message: expected command `/Users/runner/.cargo/bin/cargo` to be somewhere in PATH: No such file or directory (os error 2)

error: could not compile `cargo` (test "testsuite") due to 2 previous errors
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Linux aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40984580202/job/123832493463
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:2622 The operation was canceled.
```text
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::utils::test::git_version_empty ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::utils::test::git_version_version ... ok
test sources::git::utils::test::git_version_version_platform ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test context::tests::disables_multiplexing ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.66s

     Running tests/build-std/main.rs (target/debug/deps/build_std-facbcf6b7c0bcc4e)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-0934dd926c1d8cef)
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
...
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::dep_of_artifact_dep_same_target_specified ... ok
test artifact_dep::decouple_same_target_transitive_dep_from_artifact_dep ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::clean_spec_reserved ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
...
test directory::bad_file_checksum ... ok
test directory::git_override_requires_lockfile ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / Clippy Windows x86_64 MSVC** [cancelled, attempt 1] failed steps ['Run cargo clippy --workspace --all-targets --no-deps --keep-going'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40984580202/job/123832493494
  - annotation failure `.github`:1 The strategy configuration was canceled because "clippy.macOS_aarch64_macos-15" failed
  - annotation failure `.github`:737 The operation was canceled.
```text
    Checking unarray v0.1.4
    Checking proptest v1.11.0
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40984580202/job/123832493584
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:1533 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.87s

     Running tests/build-std/main.rs (target/debug/build/cargo/a16e3aa3ebd35f45/out/build_std-a16e3aa3ebd35f45)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/098c81b7ddc2a954/out/testsuite-098c81b7ddc2a954)
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test build_script::host_runner_build_script_without_target ... ok
test build_script::generate_good_d_files ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40984580202/job/123832493587
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:940 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.17s

     Running tests/build-std/main.rs (target/debug/deps/build_std-a9cefe4d15213490)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-e319efe02efbdd55)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Linux x86_64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/40984580202/job/123832493620
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.macOS_aarch64_nightly_mac" failed
  - annotation failure `.github`:1259 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::utils::test::git_version_version_unreleased ... ok
test sources::git::utils::test::git_version_version_vendor ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::utils::tests::scp_to_ssh_produces_parseable_cache_urls ... ok
test sources::git::utils::test::git_version_empty ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.77s

     Running tests/build-std/main.rs (target/debug/build/cargo/45776998eca583a5/out/build_std-45776998eca583a5)
...
     Running tests/testsuite/main.rs (target/debug/build/cargo/2b4511dcbe6b5240/out/testsuite-2b4511dcbe6b5240)

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::compile_path_dep_then_change_version ... ok
test build::close_output_during_drain ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- … 9 more failing jobs: Tests Linux x86_64 beta, Tests Linux x86_64 stable, Tests Windows aarch64 MSVC nightly, Tests Windows aarch64 MSVC stable, Tests Windows x86_64 MSVC nightly, Tests Windows x86_64 MSVC stable, Tests Windows x86_64 gnu nightly, Tests macOS aarch64 nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Spell Check with Typos=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=cancelled, Tests Linux aarch64 nightly=cancelled, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=cancelled, Tests Linux aarch64 stable=cancelled, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=cancelled, Tests Linux x86_64 beta=cancelled, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=cancelled, Tests Linux x86_64 nightly=cancelled, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=cancelled, Tests Linux x86_64 stable=cancelled, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=cancelled, Tests Windows aarch64 MSVC nightly=cancelled, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=cancelled, Tests Windows aarch64 MSVC stable=cancelled, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=cancelled, Tests Windows x86_64 MSVC nightly=cancelled, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=cancelled, Tests Windows x86_64 MSVC stable=cancelled, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=cancelled, Tests Windows x86_64 gnu nightly=cancelled, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=cancelled, Tests macOS aarch64 nightly=cancelled, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=failure, Tests macOS aarch64 stable=success, Tests macOS aarch64 stable=success, Timing HTML report=success, Timing HTML report=success, Timing HTML report=success, build_std=success, build_std=success, build_std=success, check-version-bump=success, check-version-bump=success, check-version-bump=success, conclusion=failure, conclusion=failure, conclusion=success, docs=success, docs=success, docs=success, lint-docs=success, lint-docs=success, lint-docs=success, lockfile=success, lockfile=success, lockfile=success, msrv=success, msrv=success, msrv=success, resolver=success, resolver=success, resolver=success, rustfmt=success, rustfmt=success, rustfmt=success, schema=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-10-30T12:24:11Z head `f86b707c77`; removed 2026-10-30T13:00:30Z merged; merged 2026-10-30T13:00:31Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 1 files
artefact matches in base files: none
#### Candidate partners (1: landed in (t_ci, group creation] + in flight ahead)
- #17664 [landed] 2026-10-30T00:35:06Z Update outdated registry function comments (#17664) — 1 files, no match

### 32. `rust-lang/cargo#17665@2026-11-02T14:52:48Z`
- PR: https://github.com/rust-lang/cargo/pull/17665 · removed 2026-11-02T14:52:48Z by github-merge-queue · admitted 2026-11-02T14:42:37Z · group head `1db931efc8d3` · base `6238f6fd61bf`
- PR files (2): `src/sources/registry/http_remote.rs`, `tests/testsuite/registry.rs`
- head at attempt `a6c85b6d3766` (merge-group commit parent); t_ci 2026-11-02T00:32:52Z; head at next event `ab8bdc8ab5d4`; next event {'at': '2026-11-04T02:56:21Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-04T02:56:21Z head `ab8bdc8ab5` → merged
- final: MERGED head `ab8bdc8ab5d4` merged 2026-11-04T03:33:20Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/testsuite/https.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 6 files
#### Failing jobs
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/41464574804/job/125341979488
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:3051 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.18s

     Running tests/testsuite/main.rs (target/debug/build/cargo/aa65dd26f3e3aed9/out/testsuite-aa65dd26f3e3aed9)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::clean_spec_reserved ... ok
test clean::doc_with_package_selection ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::simple_install ... ok
test directory::version_missing ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::document_only_lib ... ok
...
test freshness_checksum::rebuild_on_mid_build_file_modification ... ok
test freshness_checksum::no_rebuild_when_rename_dir ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
...
test freshness_mtime::rebuild_if_build_artifacts_move_forward_in_time ... ok
test freshness_mtime::no_rebuild_when_rename_dir ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Linux aarch64 nightly** [cancelled, attempt 1] failed steps ['Clear test output'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/41464574804/job/125341979540
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:20 The operation was canceled.
```text
test sources::git::known_hosts::tests::validate_bracketed_host_with_port ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.36s

     Running tests/build-std/main.rs (target/debug/build/cargo/7e7e4273a4b6ba24/out/build_std-7e7e4273a4b6ba24)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/3d5a4b4f23aeba0e/out/testsuite-3d5a4b4f23aeba0e)
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::clean_spec_reserved ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::multiple_installs ... ok
...
test directory::root_dir_file_macro ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
... [excerpt truncated] ...
test patch::unused_git ... ok
test path::cargo_compile_with_root_dev_deps ... ok
...
test registry::disallow_network_git ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::different_version ... ok
test rename_deps::rename_dependency ... ok
test replace::invalid_semver_version ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
test run::run_bin_example ... ok
test run::run_dylib_dep ... ok
...
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_target ... ok
test rustdoc::rustdoc_simple ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::cargo::warning_without_edition ... ok
```
- **CI / Tests Linux x86_64 beta** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/41464574804/job/125341979612
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:5406 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::utils::test::git_version_empty ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::graph::path_to_case ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.91s

     Running tests/build-std/main.rs (target/debug/build/cargo/3bb1ca85d6a6d208/out/build_std-3bb1ca85d6a6d208)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_relative ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test clean::explicit_target_dir_tag_not_present ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_valid ... ok
test clean::quiet_does_not_show_summary ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
...
test standard_lib::check_std ... ignored, requires nightly
test standard_lib::depend_same_as_std ... ignored, requires nightly
test standard_lib::different_features ... ignored, requires nightly
test standard_lib::doc ... ignored, requires nightly
test standard_lib::doctest ... ignored, requires nightly
...
test test::bench_without_name ... ok
test test::bad_example ... ok
test ssh::same_key_different_hostname ... ok
test test::bin_env_for_test ... ok
test test::bin_is_preserved ... ok
...
test update::update_precise_first_run ... ok
test update::update_precise_do_not_force_update_deps ... ok
test update::update_precise_mismatched ... ok
test update::update_recursive_conflicts_with_precise ... ok
test update::update_recursive ... ok
...
test yank::explicit_version ... ok

failures:

---- https::self_signed_should_fail stdout ----
running `/home/runner/work/cargo/cargo/target/debug/cargo fetch`

thread 'https::self_signed_should_fail' (71782) panicked at tests/testsuite/https.rs:59:10:

--- Expected
++++ actual:   stderr
   1    1 | [UPDATING] git repository `https://127.0.0.1:[..]/repos/bar.git`
   2      - fatal: unable to access 'https://127.0.0.1:[..]/repos/bar.git/': server certificate verification failed. CAfile: none CRLfile: none
        2 + fatal: unable to access 'https://127.0.0.1:32769/repos/bar.git/': SSL certificate verification failed: certificate signer not trusted. (CAfile: /etc/ssl/certs/ca-certificates.crt CRLfile: none)
   3    3 | [ERROR] failed to get `bar` as a dependency of package `foo v0.1.0 ([ROOT]/foo)`
   4    4 | 
   5    5 | Caused by:
   6    6 |   failed to load source for dependency `bar`
   7    7 | 
   8    8 | Caused by:
```
- **CI / Tests Linux aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/41464574804/job/125341979628
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:125 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.66s

     Running tests/build-std/main.rs (target/debug/deps/build_std-facbcf6b7c0bcc4e)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/deps/testsuite-0934dd926c1d8cef)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_direct_deps_paths_in_rustc_args ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::clean_verbose ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
...
test directory::root_dir_file_macro ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
... [excerpt truncated] ...
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::missing_version ... ok
test replace::multiple_specs ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
test run::run_bin_example ... ok
test run::run_example_autodiscover_2015 ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test rustup::custom_calls_other_cargo ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
test sbom::simple ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
```
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/41464574804/job/125341979631
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:2399 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.02s

     Running tests\build-std\main.rs (target\debug\build\cargo/996fa0c146fbad0e\out\build_std-996fa0c146fbad0e.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/2ef6244d39e24006\out\testsuite-2ef6244d39e24006.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::registry ... ok
test clean::package_cleans_all_the_things ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/41464574804/job/125341979676
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:2262 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.57s

     Running tests\build-std\main.rs (target\debug\build\cargo/445cca9feb4a10df\out\build_std-445cca9feb4a10df.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/bf73de3b82fb1ed3\out\testsuite-bf73de3b82fb1ed3.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test check::check_fixable_warning_for_clippy ... ok
test check::check_unit_test_profile ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- … 8 more failing jobs: Tests Linux x86_64 nightly, Tests Linux x86_64 stable, Tests Windows aarch64 MSVC nightly, Tests Windows aarch64 MSVC stable, Tests Windows x86_64 MSVC stable, Tests macOS aarch64 stable, conclusion, docs
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
- 2026-11-04T02:22:31Z commit `c5b1c77334` parents=1 test: cover HTTP response code 410 and 451 — files: `tests/testsuite/registry.rs`
- 2026-11-04T02:22:32Z commit `ab8bdc8ab5` parents=1 fix(registry): handle HTTP 410/451 for missing crates — files: `src/sources/registry/http_remote.rs`, `tests/testsuite/registry.rs`
- 2026-11-04T02:22:36Z force_push `ab8bdc8ab5` parents=1 fix(registry): handle HTTP 410/451 for missing crates — files: `src/sources/registry/http_remote.rs`, `tests/testsuite/registry.rs`
#### Later queue events
added 2026-11-04T02:56:21Z head `ab8bdc8ab5`; merged 2026-11-04T03:33:20Z; removed 2026-11-04T03:33:20Z merged
#### Comments (removal → next admission or +7 d)
- 2026-11-04T02:22:40Z **rustbot** (COLLABORATOR): This PR was rebased onto a different master commit. Here's a [range-diff](https://triagebot.infra.rust-lang.org/gh-range-diff/rust-lang/cargo/3da01bfa5482f7475e358d569a10dd1743bb4618..a6c85b6d3766972351f571f95e2fff29eaac47b4/3c747ea3ead23951c1b43a5edfcbdb449135ddeb..ab8bdc8ab5d47f98f600e8efc633ba1268a66963) highlighting what actually changed. ⏎  ⏎ *Rebasing is a normal part of keeping PRs up to date, so no action is needed—this note is just to help reviewers.*
#### Base since merge base (compare head…group base): ahead_by 7, 5 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17669 [landed] 2026-11-02T13:35:35Z chore(deps): update actions/deploy-pages action to v5.0.1 (#17669) — 1 files, no match
- #17670 [landed] 2026-11-02T13:36:25Z chore(deps): update rust-lang/crates-io-auth-action action to v1.0.6 (#17670) — 1 files, no match

### 33. `rust-lang/cargo#17689@2026-11-10T01:35:14Z`
- PR: https://github.com/rust-lang/cargo/pull/17689 · removed 2026-11-10T01:35:14Z by github-merge-queue · admitted 2026-11-10T01:02:50Z · group head `8637aeeac153` · base `7548a1caf165`
- PR files (2): `src/ops/cargo_compile/mod.rs`, `tests/testsuite/profile_settings.rs`
- head at attempt `498d3bee6020` (merge-group commit parent); t_ci 2026-11-10T00:28:38Z; head at next event `498d3bee6020`; next event {'at': '2026-11-10T01:37:08Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-10T01:37:08Z head `498d3bee60` → merged
- final: MERGED head `498d3bee6020` merged 2026-11-10T02:13:45Z
- facts: runs found True; bad run conclusions ['cancelled', 'failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`
- base delta to merge commit: 1 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/42732917155/job/129555108595
  - annotation failure `.github`:42 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
Cleaning old directories...
Downloading linkchecker source...
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    277 100    277   0      0   2864      0                              0
100    277 100    277   0      0   2863      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    277 100    277   0      0   2836      0                              0
100    277 100    277   0      0   2835      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
 INFO HTML book written to `/home/runner/work/cargo/cargo/target/../doc/book/book`
Running linkchecker on "linkcheck"...
error: invalid key-value pair, expected key
 --> linkchecker/Cargo.toml:1:1
  |
1 | {"message":"API rate limit exceeded for 9.234.23.60. (But here's the good news: Authenticated requests get a higher rate limit. Check...
  | ^
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/42732917155/job/129567865013
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
- **CI / docs** [cancelled, attempt 2] failed steps ['Run rustup component add rust-docs'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/42732917155/job/129568325587
  - annotation failure `.github`:1 The run was canceled by @Muscraft.
  - annotation failure `.github`:8 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
##[endgroup]
info: downloading component rust-docs
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [cancelled, attempt 2] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/42732917155/job/129568442186
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-10T01:37:08Z head `498d3bee60`; merged 2026-11-10T02:13:45Z; removed 2026-11-10T02:13:45Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 17, 13 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 34. `rust-lang/cargo#17708@2026-11-11T16:55:08Z`
- PR: https://github.com/rust-lang/cargo/pull/17708 · removed 2026-11-11T16:55:08Z by github-merge-queue · admitted 2026-11-11T16:41:06Z · group head `54d64cf6d10c` · base `ede6cefea973`
- PR files (7): `.github/workflows/main.yml`, `Cargo.lock`, `crates/cargo-util-config/Cargo.toml`, `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/credentials.schema.json`, `crates/cargo-util-config/src/schema.rs`, `crates/cargo-util-config/src/value.rs`
- head at attempt `1111cac298fe` (merge-group commit parent); t_ci 2026-11-11T04:33:12Z; head at next event `1111cac298fe`; next event {'at': '2026-11-11T17:29:20Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-11T17:29:20Z head `1111cac298` → merged
- final: MERGED head `1111cac298fe` merged 2026-11-11T18:05:54Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `etc/apt/apt-mirrors.txt`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43060792721/job/130662482944
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:2413 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.53s

     Running tests\build-std\main.rs (target\debug\build\cargo/b26e163af17e7664\out\build_std-b26e163af17e7664.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/b8dbde620ccd4c88\out\testsuite-b8dbde620ccd4c88.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_artifact_and_no_artifact_dep_to_same_package_within_the_same_dep_category ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::debug_release_ok ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43060792721/job/130662482959
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:3509 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.94s

     Running tests\build-std\main.rs (target\debug\build\cargo/85c3a311fc2db3eb\out\build_std-85c3a311fc2db3eb.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/67b35fc65befcad7\out\testsuite-67b35fc65befcad7.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::document_only_lib ... ok
...
test freshness_checksum::rebuild_on_mid_build_file_modification ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
...
test git::dev_deps_with_testing ... ok
test git::dep_with_changed_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::dirty_submodule ... ok
test git::dont_require_submodules_are_checked_out ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::forward_compatible ... ok
test global_cache_tracker::compatible_with_older_cargo ... ok
...
test lints::unused_dependencies::allow_rustflags ... ok
test lints::unused_dependencies::allow_attribute ... ok
##[error]The operation was canceled.
Post job cleanup.
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43060792721/job/130662482985
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:2998 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.75s

     Running tests\build-std\main.rs (target\debug\build\cargo/40200d747d9d6246\out\build_std-40200d747d9d6246.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/429b7e0f86bda810\out\testsuite-429b7e0f86bda810.exe)
...
test alt_registry::sparse_lockfile ... ok
test alt_registry::registry_and_git_dep_works ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::simple_install ... ok
test doc::bin_private_items ... ok
test directory::workspace_different_locations ... ok
test doc::crate_versions ... ok
test doc::bin_private_items_deps ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::document_only_lib ... ok
test doc::doc_workspace_open_help_message ... ok
...
test freshness::reuse_workspace_lib ... ok
test freshness::unused_optional_dep ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43060792721/job/130662483014
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:4144 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.19s

     Running tests/build-std/main.rs (target/debug/build/cargo/e20043098bb8dcd5/out/build_std-e20043098bb8dcd5)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s
     Running tests/testsuite/main.rs (target/debug/build/cargo/15f8da672f781efa/out/testsuite-15f8da672f781efa)

...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
...
test git::dev_deps_with_testing ... ok
test git::dep_with_changed_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::dirty_submodule ... ok
test git::dont_require_submodules_are_checked_out ... ok
...
test global_cache_tracker::max_size ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help ... ok
...
test list_availables::rustdoc_list_availables ... ok
test local_registry::depend_on_yanked ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::invalid_dir_bad ... ok
test local_registry::interdependent ... ok
...
test lockfile_compat::preserve_old_format_if_no_update_needed ... ok
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
...
test lockfile_path::config_run_embed ... ok
test login::empty_login_token ... ok
test login::login_with_differently_sized_token ... ok
test login::invalid_login_token ... ok
test login::login_with_no_cargo_dir ... ok
...
test messages::deduplicate_errors ... ok
test messages::deduplicate_messages_basic ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_basic ... ok
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43060792721/job/130662483091
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:3185 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.89s

     Running tests\build-std\main.rs (target\debug\deps\build_std-f783e9f27823e13d.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\deps\testsuite-10b41801fd4ef302.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::clean_workspace_does_not_touch_non_workspace_packages ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::simple_install ... ok
test doc::bin_private_items ... ok
test directory::workspace_different_locations ... ok
test doc::crate_versions ... ok
test doc::bin_private_items_deps ... ok
...
test doc::document_only_lib ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::link_to_private_item ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dont_require_submodules_are_checked_out ... ok
test git::dirty_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::doctest_same_name ... ok
test git::fetch_downloads ... ok
...
test glob_targets::check_bin ... ok
test glob_targets::check_example ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run sudo apt update -y && sudo apt install gdb lldb gcc-multilib -y'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43060792721/job/130662483130
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:173 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Ign:3 http://azure.archive.ubuntu.com/ubuntu resolute-updates InRelease
Err:2 https://security.ubuntu.com/ubuntu resolute InRelease
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:4 http://azure.archive.ubuntu.com/ubuntu resolute-backports InRelease
Ign:3 https://archive.ubuntu.com/ubuntu resolute-updates InRelease
...
Ign:4 https://archive.ubuntu.com/ubuntu resolute-backports InRelease
Err:3 https://security.ubuntu.com/ubuntu resolute-updates InRelease
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:5 https://archive.ubuntu.com/ubuntu resolute-security InRelease
Err:4 https://security.ubuntu.com/ubuntu resolute-backports InRelease
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Err:5 https://security.ubuntu.com/ubuntu resolute-security InRelease
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Fetched 302 kB in 3min 20s (1505 B/s)
Reading package lists...
Building dependency tree...
Reading state information...
Warning: Failed to fetch mirror+file:/etc/apt/apt-mirrors.txt/dists/resolute/InRelease  Temporary failure resolving 'security.ubuntu.com'
2 packages can be upgraded. Run 'apt list --upgradable' to see them.
Warning: Failed to fetch mirror+file:/etc/apt/apt-mirrors.txt/dists/resolute-updates/InRelease  Temporary failure resolving 'security.ubuntu.com'
Warning: Failed to fetch mirror+file:/etc/apt/apt-mirrors.txt/dists/resolute-backports/InRelease  Temporary failure resolving 'security.ubuntu.com'
Warning: Failed to fetch mirror+file:/etc/apt/apt-mirrors.txt/dists/resolute-security/InRelease  Temporary failure resolving 'security.ubuntu.com'
Warning: Some index files failed to download. They have been ignored, or old ones used instead.

WARNING: apt does not have a stable CLI interface. Use with caution in scripts.
...
Ign:2 https://security.ubuntu.com/ubuntu resolute-updates/main amd64v3 libc6-dev-i386 amd64 2.43-2ubuntu2.4
Err:2 mirror+file:/etc/apt/apt-mirrors.txt resolute-updates/main amd64v3 libc6-dev-i386 amd64 2.43-2ubuntu2.4
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:3 https://archive.ubuntu.com/ubuntu resolute-updates/main amd64v3 libc6-x32 amd64 2.43-2ubuntu2.4
Ign:5 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32gcc-s1 amd64 16-20260322-1ubuntu1
...
Ign:3 https://security.ubuntu.com/ubuntu resolute-updates/main amd64v3 libc6-x32 amd64 2.43-2ubuntu2.4
Err:3 mirror+file:/etc/apt/apt-mirrors.txt resolute-updates/main amd64v3 libc6-x32 amd64 2.43-2ubuntu2.4
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:5 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32gcc-s1 amd64 16-20260322-1ubuntu1
Ign:6 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32gomp1 amd64 16-20260322-1ubuntu1
Ign:4 https://security.ubuntu.com/ubuntu resolute-updates/main amd64v3 libc6-dev-x32 amd64 2.43-2ubuntu2.4
Err:4 mirror+file:/etc/apt/apt-mirrors.txt resolute-updates/main amd64v3 libc6-dev-x32 amd64 2.43-2ubuntu2.4
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Err:5 https://security.ubuntu.com/ubuntu resolute/main amd64v3 libx32gcc-s1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:6 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32gomp1 amd64 16-20260322-1ubuntu1
Ign:7 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32gomp1 amd64 16-20260322-1ubuntu1
...
Ign:8 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32itm1 amd64 16-20260322-1ubuntu1
Err:6 https://security.ubuntu.com/ubuntu resolute/main amd64v3 lib32gomp1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Err:7 https://security.ubuntu.com/ubuntu resolute/main amd64v3 libx32gomp1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:9 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32itm1 amd64 16-20260322-1ubuntu1
Ign:8 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32itm1 amd64 16-20260322-1ubuntu1
...
Ign:9 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32itm1 amd64 16-20260322-1ubuntu1
Err:8 https://security.ubuntu.com/ubuntu resolute/main amd64v3 lib32itm1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:11 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32atomic1 amd64 16-20260322-1ubuntu1
Ign:10 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32atomic1 amd64 16-20260322-1ubuntu1
Err:9 https://security.ubuntu.com/ubuntu resolute/main amd64v3 libx32itm1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:12 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32asan8 amd64 16-20260322-1ubuntu1
Ign:11 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32atomic1 amd64 16-20260322-1ubuntu1
Err:10 https://security.ubuntu.com/ubuntu resolute/main amd64v3 lib32atomic1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:13 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32asan8 amd64 16-20260322-1ubuntu1
Ign:12 https://archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32asan8 amd64 16-20260322-1ubuntu1
Err:11 https://security.ubuntu.com/ubuntu resolute/main amd64v3 libx32atomic1 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:14 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32ubsan1 amd64 16-20260322-1ubuntu1
Err:12 https://security.ubuntu.com/ubuntu resolute/main amd64v3 lib32asan8 amd64 16-20260322-1ubuntu1
  Temporary failure resolving 'azure.archive.ubuntu.com'
  Temporary failure resolving 'archive.ubuntu.com'
  Temporary failure resolving 'security.ubuntu.com'
Ign:15 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32stdc++6 amd64 16-20260322-1ubuntu1
Ign:16 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32ubsan1 amd64 16-20260322-1ubuntu1
Ign:17 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 lib32quadmath0 amd64 16-20260322-1ubuntu1
Get:18 http://azure.archive.ubuntu.com/ubuntu resolute/main amd64v3 libx32quadmath0 amd64 16-20260322-1ubuntu1 [160 kB]
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux aarch64 stable, Tests Linux x86_64 beta, Tests Linux x86_64 nightly, Tests Windows x86_64 MSVC stable, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, cargo_deny (advisories)=success, cargo_deny (bans licenses sources)=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-11T17:29:20Z head `1111cac298`; removed 2026-11-11T18:05:53Z merged; merged 2026-11-11T18:05:54Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 7, 4 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17711 [landed] 2026-11-11T07:52:10Z Update documentation about adding new publishable crates (#17711) — 1 files, no match
- #17709 [landed] 2026-11-11T12:33:16Z chore: bump to 0.103.0; update changelog (#17709) — 3 files, no match

### 35. `rust-lang/cargo#17714@2026-11-12T19:06:33Z`
- PR: https://github.com/rust-lang/cargo/pull/17714 · removed 2026-11-12T19:06:33Z by github-merge-queue · admitted 2026-11-12T18:33:09Z · group head `47bf710a732c` · base `cc00aa41d556`
- PR files (3): `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`, `src/workspace/workspace.rs`
- head at attempt `2088785356ce` (merge-group commit parent); t_ci 2026-11-11T23:17:44Z; head at next event `75ec14a2ec8a`; next event {'at': '2026-11-12T19:08:10Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-12T19:08:10Z head `2088785356` → failed_checks; 2026-11-13T02:47:16Z head `ad44a5ab0d` → merged
- final: MERGED head `ad44a5ab0d23` merged 2026-11-13T03:21:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `config.schema.json`, `crates/cargo-util-config/src/schema.rs`, `tmp/.tmpaURhjC/example.rs`
- base delta to merge commit: 14 files
#### Failing jobs
- **CI / Clippy macOS aarch64** [failure, attempt 1] failed steps ['Run cargo clippy --workspace --all-targets --no-deps --keep-going'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43281061658/job/131402120735
  - annotation failure `.github`:801 Process completed with exit code 101.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
warning: `cargo-credential-libsecret` (manifest) generated 1 warning
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2m 12s
error: warnings are denied by `build.warnings` configuration
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / schema** [failure, attempt 1] failed steps ['Run cargo test -p cargo-util-schemas -p cargo-util-config -F unstable-schema'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43281061658/job/131402120774
  - annotation failure `.github`:366 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test key::tests::array_item_key_path_display ... ok
test schema::dump_credentials_schema ... ok
test schema::dump_config_schema ... FAILED

failures:

---- schema::dump_config_schema stdout ----

thread 'schema::dump_config_schema' (4336) panicked at crates/cargo-util-config/src/schema.rs:1102:5:

---- expected: src/../config.schema.json
++++ actual:   In-memory
   1    1 | {
...


failures:
    schema::dump_config_schema

test result: FAILED. 2 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

error: test failed, to rerun pass `-p cargo-util-config --lib`
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / docs** [failure, attempt 1] failed steps ['Run semver-check'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43281061658/job/131402120815
  - annotation failure `.github`:60 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Running test from line 479
Running test from line 512
error: test failed for example starting on line 512: expected failure, got success /tmp/.tmpaURhjC/example.rs
===== Contents:
#![allow(unused)]
...


##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / Clippy Windows x86_64 MSVC** [cancelled, attempt 1] failed steps ['Run cargo clippy --workspace --all-targets --no-deps --keep-going'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43281061658/job/131402121127
  - annotation failure `.github`:1 The strategy configuration was canceled because "clippy.macOS_aarch64_macos-15" failed
  - annotation failure `.github`:778 The operation was canceled.
```text
    Checking resolver-tests v0.0.0 (D:\a\cargo\cargo\crates\resolver-tests)
    Checking xtask-bump-check v0.0.0 (D:\a\cargo\cargo\crates\xtask-bump-check)
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43281061658/job/131421960204
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17719 (unrelated files): CI | conclusion | Conclusion, #17722 (unrelated files): CI | conclusion | Conclusion, #17724 (unrelated files): CI | conclusion | Conclusion, #17731 (unrelated files): CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-12T19:08:10Z head `75ec14a2ec`; removed 2026-11-12T19:41:49Z failed_checks; added 2026-11-13T02:47:16Z head `ad44a5ab0d`; removed 2026-11-13T03:21:05Z merged; merged 2026-11-13T03:21:06Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 31 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17713 [landed] 2026-11-12T04:57:04Z refactor: Misc cleanup while playing with config (#17713) — 11 files, no match
- #17718 [landed] 2026-11-12T17:50:44Z Unified invoked.timestamp location for compilation and build script units (#17718) — 12 files, no match

### 36. `rust-lang/cargo#17714@2026-11-12T19:41:49Z`
- PR: https://github.com/rust-lang/cargo/pull/17714 · removed 2026-11-12T19:41:49Z by github-merge-queue · admitted 2026-11-12T19:08:10Z · group head `33382e0c3290` · base `cc00aa41d556`
- PR files (3): `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`, `src/workspace/workspace.rs`
- head at attempt `2088785356ce` (merge-group commit parent); t_ci 2026-11-11T23:17:44Z; head at next event `ad44a5ab0d23`; next event {'at': '2026-11-13T02:47:16Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-13T02:47:16Z head `ad44a5ab0d` → merged
- final: MERGED head `ad44a5ab0d23` merged 2026-11-13T03:21:06Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `config.schema.json`, `crates/cargo-util-config/src/schema.rs`, `tmp/.tmpHGhgbD/example.rs`
- base delta to merge commit: 14 files
#### Failing jobs
- **CI / Clippy Windows x86_64 MSVC** [cancelled, attempt 1] failed steps ['Run cargo clippy --workspace --all-targets --no-deps --keep-going'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43287077098/job/131423190882
  - annotation failure `.github`:1 The strategy configuration was canceled because "clippy.macOS_aarch64_macos-15" failed
  - annotation failure `.github`:772 The operation was canceled.
```text
    Checking home v0.5.14 (D:\a\cargo\cargo\crates\home)
    Checking xtask-build-man v0.0.0 (D:\a\cargo\cargo\crates\xtask-build-man)
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Clippy macOS aarch64** [failure, attempt 1] failed steps ['Run cargo clippy --workspace --all-targets --no-deps --keep-going'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43287077098/job/131423190962
  - annotation failure `.github`:801 Process completed with exit code 101.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
warning: `cargo-credential-libsecret` (manifest) generated 1 warning
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2m 19s
error: warnings are denied by `build.warnings` configuration
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / schema** [failure, attempt 1] failed steps ['Run cargo test -p cargo-util-schemas -p cargo-util-config -F unstable-schema'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43287077098/job/131423191016
  - annotation failure `.github`:366 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test key::tests::array_item_key_path_display ... ok
test schema::dump_credentials_schema ... ok
test schema::dump_config_schema ... FAILED

failures:

---- schema::dump_config_schema stdout ----

thread 'schema::dump_config_schema' (4192) panicked at crates/cargo-util-config/src/schema.rs:1102:5:

---- expected: src/../config.schema.json
++++ actual:   In-memory
   1    1 | {
...


failures:
    schema::dump_config_schema

test result: FAILED. 2 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

error: test failed, to rerun pass `-p cargo-util-config --lib`
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / docs** [failure, attempt 1] failed steps ['Run semver-check'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43287077098/job/131423191617
  - annotation failure `.github`:60 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Running test from line 479
Running test from line 512
error: test failed for example starting on line 512: expected failure, got success /tmp/.tmpHGhgbD/example.rs
===== Contents:
#![allow(unused)]
...


##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43287077098/job/131442909556
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17719 (unrelated files): CI | conclusion | Conclusion, #17722 (unrelated files): CI | conclusion | Conclusion, #17724 (unrelated files): CI | conclusion | Conclusion, #17731 (unrelated files): CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
- 2026-11-13T01:59:29Z commit `5a36d109f6` parents=1 feat(config): Expose TomlProfile type — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T01:59:56Z commit `5b54076619` parents=1 feat(config): Add to schema fields that are directly deserialized using existing types — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T02:00:07Z commit `734d1cde47` parents=1 fix(config): Fix schema for StringList — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T02:01:35Z commit `14c576b81e` parents=1 fix(config): Fix schema for PathAndArgs — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T02:01:45Z commit `c93f5f6b8f` parents=1 fix(config): Correct the schema for build.jobs — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T02:01:45Z commit `30b7248c5a` parents=1 fix(config): Correct the casing for extern-map/term-integration — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T02:01:45Z commit `ad44a5ab0d` parents=1 feat(config): Add a catch-all for [unstable] — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
- 2026-11-13T02:02:07Z force_push `ad44a5ab0d` parents=1 feat(config): Add a catch-all for [unstable] — files: `crates/cargo-util-config/config.schema.json`, `crates/cargo-util-config/src/schema.rs`
#### Later queue events
added 2026-11-13T02:47:16Z head `ad44a5ab0d`; removed 2026-11-13T03:21:05Z merged; merged 2026-11-13T03:21:06Z
#### Comments (removal → next admission or +7 d)
- 2026-11-12T20:08:07Z **weihanglo** (MEMBER): schema.json need an update? ⏎  ⏎ I am not sure why CI passed before. ⏎  ⏎ ``` ⏎ thread 'schema::dump_config_schema' (4192) panicked at crates/cargo-util-config/src/schema.rs:1102:5: ⏎  ⏎ ---- expected: src/../config.schema.json ⏎ ++++ actual:   In-memory ⏎    1    1 | { ⏎    2    2 |   "$schema": "https://json-schema.org/draft/2020-12/schema", ⏎    3    3 |   "title": "Config", ⏎    4    4 |   "description": "Cargo's `.cargo/config.toml` file", ⏎    5    5 |   "type": "object", ⏎           ⋮ ⏎ 1150 1150 |           ] ⏎ 1151 1151 |         } ⏎ 1152 1152 |       } ⏎ 1153 1153 |     }, ⏎ 1154 1154 |     "StringOrVec": { ⏎ 1155      -       "description": "This can be parsed from either a TOML string or array,\nbut is always stored as a vector.", ⏎ 1156      -       "type": [ ⏎ 1157      -    
- 2026-11-13T02:02:10Z **rustbot** (COLLABORATOR): This PR was rebased onto a different master commit. Here's a [range-diff](https://triagebot.infra.rust-lang.org/gh-range-diff/rust-lang/cargo/8f71b6c11636d6895a003e605b892831eb26d948..2088785356ce0b3c0a1c39a390da4c323768a458/d915ceb3ee41b707b14e02354682e10746d8329b..ad44a5ab0d233f51a9ec70d673ff9aca456b69a2) highlighting what actually changed. ⏎  ⏎ *Rebasing is a normal part of keeping PRs up to date, so no action is needed—this note is just to help reviewers.*
#### Base since merge base (compare head…group base): ahead_by 10, 31 files
artefact matches in base files: none
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17713 [landed] 2026-11-12T04:57:04Z refactor: Misc cleanup while playing with config (#17713) — 11 files, no match
- #17718 [landed] 2026-11-12T17:50:44Z Unified invoked.timestamp location for compilation and build script units (#17718) — 12 files, no match

### 37. `rust-lang/cargo#17719@2026-11-12T23:01:11Z`
- PR: https://github.com/rust-lang/cargo/pull/17719 · removed 2026-11-12T23:01:11Z by github-merge-queue · admitted 2026-11-12T22:26:39Z · group head `fba554b4793e` · base `cc00aa41d556`
- PR files (3): `Cargo.lock`, `credential/cargo-credential-libsecret/Cargo.toml`, `doc/book/src/reference/semver.md`
- head at attempt `bcd15deb8c38` (merge-group commit parent); t_ci 2026-11-12T21:53:05Z; head at next event `bcd15deb8c38`; next event {'at': '2026-11-12T23:03:44Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-12T23:03:44Z head `bcd15deb8c` → merged
- final: MERGED head `bcd15deb8c38` merged 2026-11-12T23:42:32Z
- facts: runs found True; bad run conclusions ['cancelled', 'failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43319993989/job/131537843384
  - annotation failure `.github`:42 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
Cleaning old directories...
Downloading linkchecker source...
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    279 100    279   0      0   4723      0                              0
100    279 100    279   0      0   4719      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    279 100    279   0      0   4666      0                              0
100    279 100    279   0      0   4662      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
 INFO HTML book written to `/home/runner/work/cargo/cargo/target/../doc/book/book`
Running linkchecker on "linkcheck"...
error: invalid key-value pair, expected key
 --> linkchecker/Cargo.toml:1:1
  |
1 | {"message":"API rate limit exceeded for 13.87.216.113. (But here's the good news: Authenticated requests get a higher rate limit. Che...
  | ^
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43319993989/job/131555381167
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
- **CI / docs** [cancelled, attempt 2] failed steps ['Ensure intradoc links are valid'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43319993989/job/131556637684
  - annotation failure `.github`:1 Canceling since a higher priority waiting request for CI-refs/heads/gh-readonly-queue/master/pr-17719-cc00aa41d556e87fd062adf7a8660f1cbc142c42 exists
  - annotation failure `.github`:403 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
    Checking powerfmt v0.2.0
    Checking winnow v1.0.3
##[error]The operation was canceled.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [cancelled, attempt 2] failed steps [] · log HTTP 1404 · https://github.com/rust-lang/cargo/actions/runs/43319993989/job/131557258461
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, cargo_deny (advisories)=success, cargo_deny (bans licenses sources)=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17714 (unrelated files): CI | conclusion | Conclusion, #17714 (unrelated files): CI | conclusion | Conclusion, #17724 (unrelated files): CI | conclusion | Conclusion, #17722: CI | conclusion | Conclusion, #17731: CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-12T23:03:44Z head `bcd15deb8c`; merged 2026-11-12T23:42:32Z; removed 2026-11-12T23:42:32Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 0, 0 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 38. `rust-lang/cargo#17724@2026-11-13T02:04:47Z`
- PR: https://github.com/rust-lang/cargo/pull/17724 · removed 2026-11-13T02:04:47Z by github-merge-queue · admitted 2026-11-13T01:28:50Z · group head `7ce71a564a92` · base `a3ab7dbe6dc9`
- PR files (1): `.github/workflows/main.yml`
- head at attempt `f7178cf60f8c` (merge-group commit parent); t_ci 2026-11-13T00:55:22Z (fallback: PR creation); head at next event `-`; next event {'at': '2026-11-13T03:27:01Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-13T03:27:01Z head `-` → merge_conflict; 2026-11-13T04:36:40Z head `457e11886e` → merged
- final: MERGED head `457e11886ec7` merged 2026-11-13T05:14:43Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`
- base delta to merge commit: 20 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43345259804/job/131623008262
  - annotation failure `.github`:42 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
Cleaning old directories...
Downloading linkchecker source...
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    279 100    279   0      0   4523      0                              0
100    279 100    279   0      0   4522      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    279 100    279   0      0   4994      0                              0
100    279 100    279   0      0   4992      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
 INFO HTML book written to `/home/runner/work/cargo/cargo/target/../doc/book/book`
Running linkchecker on "linkcheck"...
error: invalid key-value pair, expected key
 --> linkchecker/Cargo.toml:1:1
  |
1 | {"message":"API rate limit exceeded for 134.138.35.70. (But here's the good news: Authenticated requests get a higher rate limit. Che...
  | ^
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43345259804/job/131636762904
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17714 (unrelated files): CI | conclusion | Conclusion, #17714 (unrelated files): CI | conclusion | Conclusion, #17719 (unrelated files): CI | conclusion | Conclusion, #17722 (unrelated files): CI | conclusion | Conclusion, #17731 (unrelated files): CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-13T03:27:01Z head ``; removed 2026-11-13T04:03:45Z merge_conflict; added 2026-11-13T04:36:40Z head `457e11886e`; merged 2026-11-13T05:14:43Z; removed 2026-11-13T05:14:43Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 4, 1 files
artefact matches in base files: none
#### Candidate partners (4: landed in (t_ci, group creation] + in flight ahead)
- #17726 [in_flight]   — 1 files, no match
- #17720 [in_flight]   — 1 files, no match
- #17720 [landed] 2026-11-13T01:27:08Z chore(deps): update crate-ci/typos action to v1.52.1 (#17720) — 1 files, no match
- #17726 [landed] 2026-11-13T01:28:27Z chore(deps): update actions/upload-artifact action to v7 (#17726) — 1 files, no match

### 39. `rust-lang/cargo#17731@2026-11-13T13:14:02Z`
- PR: https://github.com/rust-lang/cargo/pull/17731 · removed 2026-11-13T13:14:02Z by github-merge-queue · admitted 2026-11-13T12:40:25Z · group head `8ae4507e29ab` · base `80faef77cb26`
- PR files (1): `doc/book/src/reference/config.md`
- head at attempt `d18d423a4254` (merge-group commit parent); t_ci 2026-11-13T10:29:43Z; head at next event `d18d423a4254`; next event {'at': '2026-11-13T14:03:30Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-13T14:03:30Z head `d18d423a42` → merged
- final: MERGED head `d18d423a4254` merged 2026-11-13T14:37:35Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only True; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43427210034/job/131891467787
  - annotation failure `.github`:42 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
Cleaning old directories...
Downloading linkchecker source...
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    280 100    280   0      0  10682      0                              0
100    280 100    280   0      0  10660      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    280 100    280   0      0  11259      0                              0
100    280 100    280   0      0  11230      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
 INFO HTML book written to `/home/runner/work/cargo/cargo/target/../doc/book/book`
Running linkchecker on "linkcheck"...
error: invalid key-value pair, expected key
 --> linkchecker/Cargo.toml:1:1
  |
1 | {"message":"API rate limit exceeded for 172.210.149.20. (But here's the good news: Authenticated requests get a higher rate limit. Ch...
  | ^
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43427210034/job/131906917952
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17714 (unrelated files): CI | conclusion | Conclusion, #17714 (unrelated files): CI | conclusion | Conclusion, #17722 (unrelated files): CI | conclusion | Conclusion, #17724 (unrelated files): CI | conclusion | Conclusion, #17518: CI | conclusion | Conclusion, #17518: CI | conclusion | Conclusion, #17719: CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-13T14:03:30Z head `d18d423a42`; merged 2026-11-13T14:37:35Z; removed 2026-11-13T14:37:35Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 2, 2 files
artefact matches in base files: `Cargo.toml`
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17722 [in_flight]   — **matches: `Cargo.toml`**
- #17722 [landed] 2026-11-13T12:24:08Z chore(deps): update rust crate opener to 0.9.0 (#17722) — **matches: `Cargo.toml`**

### 40. `rust-lang/cargo#17518@2026-11-14T02:44:31Z`
- PR: https://github.com/rust-lang/cargo/pull/17518 · removed 2026-11-14T02:44:31Z by github-merge-queue · admitted 2026-11-14T02:36:47Z · group head `790778c3987c` · base `382ecb8707b8`
- PR files (14): `doc/book/src/guide/build-performance.md`, `doc/book/src/reference/profiles.md`, `src/workspace/profiles.rs`, `tests/testsuite/build.rs`, `tests/testsuite/build_script.rs`, `tests/testsuite/cross_compile.rs`, `tests/testsuite/features2.rs`, `tests/testsuite/profile_custom.rs`, `tests/testsuite/profile_settings.rs`, `tests/testsuite/profile_targets.rs`, `tests/testsuite/profile_trim_paths.rs`, `tests/testsuite/run.rs`, `tests/testsuite/rustc.rs`, `tests/testsuite/unit_graph.rs`
- head at attempt `030ea687f9ca` (merge-group commit parent); t_ci 2026-10-28T13:15:13Z; head at next event `030ea687f9ca`; next event {'at': '2026-11-14T02:49:30Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-14T02:49:30Z head `030ea687f9` → failed_checks; 2026-11-14T13:19:33Z head `2f3a5dd5cd` → merged
- final: MERGED head `2f3a5dd5cd4d` merged 2026-11-14T13:52:16Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/profile_settings.rs`
- base delta to merge commit: 1 files
#### Failing jobs
- **CI / Tests Linux x86_64 stable** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43547305053/job/132301499652
  - annotation failure `.github`:5386 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::utils::test::git_version_version_unreleased ... ok
test sources::git::utils::test::git_version_version_vendor ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::utils::test::git_version_empty ... ok
test sources::git::utils::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
...
test util::frontmatter::test::split_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.54s

     Running tests/build-std/main.rs (target/debug/build/cargo/bf3ff88023465f41/out/build_std-bf3ff88023465f41)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/3cead65f62742a67/out/testsuite-3cead65f62742a67)
...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::decouple_same_target_transitive_dep_from_artifact_dep ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_valid ... ok
test clean::quiet_does_not_show_summary ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
... [excerpt truncated] ...
...
test rename_deps::rename_and_patch ... ok
test rename_deps::rename_twice ... ok
test replace::different_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_dependency ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::print_available_targets_within_virtual_workspace ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_args ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustc_info_cache::rustc_info_cache ... ok
test rustdoc::rustdoc_json_stable ... ok
...
test sbom::artifact_dep ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::proc_macro ... ok
test sbom::simple ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
test standard_lib::check_std ... ignored, requires nightly
```
- **CI / Tests Linux x86_64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43547305053/job/132301499742
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:4770 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
Restarting services...
 systemctl restart chrony.service containerd.service cron.service hv-kvp-daemon.service multipathd.service packagekit.service php8.5-fpm.service polkit.service rsyslog.service ssh.service systemd-journald.service systemd-networkd.service systemd-resolved.service udisks2.service
Failed to connect to system scope bus via local transport: Connection refused

Service restarts being deferred:
...
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::known_hosts::tests::known_hosts_parse ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.94s

     Running tests/build-std/main.rs (target/debug/build/cargo/f990babe1c595bb4/out/build_std-f990babe1c595bb4)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::explicit_target_dir_tag_not_present ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_valid ... ok
test clean::quiet_does_not_show_summary ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
... [excerpt truncated] ...
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_error_both ... ok
test metabuild::metabuild_basic ... ok
...
test package::registry_inference_ignores_unpublishable ... ok
test package::registry_not_inferred_because_of_conflict ... ok
test package::registry_not_inferred_because_of_mismatch ... ok
test package::relative_license_include_collision ... ok
test package::registry_not_inferred_because_of_multiple_options ... ok
...
test package::workspace_with_local_and_remote_deps ... ok
test package::workspace_with_local_deps_list ... ok
test package::workspace_with_local_deps_index_mismatch ... ok
test package::workspace_with_local_deps_alternative_index ... ok
test package::workspace_with_local_deps ... ok
...
test patch::from_manifest_empty ... ok
test patch::can_update_with_alt_reg ... ok
test patch::mismatched_version ... ok
test patch::mismatched_version_from_cli_config ... ok
test patch::mismatched_version2 ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_in_virtual_with_base ... ok
test patch::patch_same_version ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_older ... ok
test patch::patch_in_virtual ... ok
...
test patch::unused_order ... ok
test path::base_without_path ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test patch::unused_git ... ok
test path::cargo_compile_with_root_dev_deps ... ok
...
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43547305053/job/132301499751
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:1702 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.31s

     Running tests\build-std\main.rs (target\debug\build\cargo/076f2a865a95ef76\out\build_std-076f2a865a95ef76.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/ae6fae94d8f38541\out\testsuite-ae6fae94d8f38541.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_add::deprecated_section::case ... ok
test cargo_add::detect_workspace_inherit_features::case ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43547305053/job/132301499771
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:4045 The operation was canceled.
```text
test sources::git::utils::test::git_version_version_vendor ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::utils::tests::scp_to_ssh_produces_parseable_cache_urls ... ok
test sources::git::utils::tests::test_absolute_submodule_url ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.71s

     Running tests/build-std/main.rs (target/debug/build/cargo/725d1ca5597265a9/out/build_std-725d1ca5597265a9)
...
     Running tests/testsuite/main.rs (target/debug/build/cargo/cd5e25e101dd0dd1/out/testsuite-cd5e25e101dd0dd1)

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_artifact_and_no_artifact_dep_to_same_package_within_the_same_dep_category ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::quiet_does_not_show_summary ... ok
test clean_legacy_layout::cargo_clean_simple ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::root_dir_file_macro ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
... [excerpt truncated] ...
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_help_message ... ok
...
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::rebuild_sub_package_then_while_package ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
...
test git::dep_with_submodule ... ok
test git::dev_deps_with_testing ... ok
test git::different_user_relative_submodules ... ok
test git::dirty_submodule ... ok
test git::dont_require_submodules_are_checked_out ... ok
...
test global_cache_tracker::offline_doesnt_auto_gc ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
...
test local_registry::invalid_dir_bad ... ok
test local_registry::interdependent ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::not_found ... ok
test local_registry::crates_io_registry_url_is_optional ... ok
...
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::v2_format_preserved ... ok
test lockfile_compat::v3_and_git ... ok
...
test login::empty_login_token ... ok
test login::login_with_no_cargo_dir ... ok
test login::login_with_differently_sized_token ... ok
test login::login_with_token_on_stdin ... ok
test login::invalid_login_token ... ok
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43547305053/job/132301499792
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:1630 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.64s

     Running tests\build-std\main.rs (target\debug\build\cargo/374ca0fe35442bd1\out\build_std-374ca0fe35442bd1.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/f9bcf8da7f4095ad\out\testsuite-f9bcf8da7f4095ad.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test build_script_extra_link_arg::link_arg_missing_target ... ok
test build_script_extra_link_arg::link_arg_transitive_not_allowed ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43547305053/job/132301499820
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_stable_ubunt" failed
  - annotation failure `.github`:2303 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.87s

     Running tests/build-std/main.rs (target/debug/build/cargo/481360a0d3a7eb57/out/build_std-481360a0d3a7eb57)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/60e284351003949b/out/testsuite-60e284351003949b)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test check::targets_selected_all ... ok
test check_cfg::build_script_override ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- … 7 more failing jobs: Tests Linux aarch64 stable, Tests Linux x86_64 beta, Tests Windows aarch64 MSVC nightly, Tests Windows x86_64 MSVC nightly, Tests Windows x86_64 gnu nightly, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17722 (unrelated files): CI | Tests macOS aarch64 nightly | Run cargo test -p cargo, #17736 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17736 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17731: CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-14T02:49:30Z head `030ea687f9`; removed 2026-11-14T02:57:45Z failed_checks; added 2026-11-14T13:19:33Z head `2f3a5dd5cd`; removed 2026-11-14T13:52:16Z merged; merged 2026-11-14T13:52:17Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 185, 252 files
artefact matches in base files: `tests/testsuite/main.rs`, `tests/testsuite/profile_settings.rs`
#### Candidate partners (51: landed in (t_ci, group creation] + in flight ahead)
- #17685 [landed] 2026-11-06T19:13:29Z fix: warn on a flag without a value (#17685) — **matches: `tests/testsuite/main.rs`**
- #17689 [landed] 2026-11-10T01:37:08Z fix: dont strip if any transtive dep has debuginfo on  (#17689) — **matches: `tests/testsuite/profile_settings.rs`**
- #17691 [landed] 2026-11-10T05:04:58Z fix: strip host deps whose debuginfo was weakened already (#17691) — **matches: `tests/testsuite/profile_settings.rs`**
- #17608 [landed] 2026-10-28T19:44:08Z Suppress `dead_code_pub_in_binary` for library test units (#17608) — 3 files, no match
- #17623 [landed] 2026-10-29T01:14:58Z perf(windows): Delay-load system DLLs that most commands don't use (#17623) — 2 files, no match
- #17664 [landed] 2026-10-30T00:35:06Z Update outdated registry function comments (#17664) — 1 files, no match
- #17666 [landed] 2026-10-30T02:43:08Z test: probe stable cargo through rustup (#17666) — 1 files, no match
- #17667 [landed] 2026-10-30T03:51:07Z chore(ci): remove Windows rustup PATH workaround (#17667) — 1 files, no match
- #17663 [landed] 2026-10-30T12:24:11Z remove deprecated tempdir (#17663) — 1 files, no match
- #17660 [landed] 2026-10-30T17:00:37Z Fix manifest schema generation: `TomlOptLevel` and `StringOrVec` (#17660) — 3 files, no match
- #17669 [landed] 2026-11-02T13:35:35Z chore(deps): update actions/deploy-pages action to v5.0.1 (#17669) — 1 files, no match
- #17670 [landed] 2026-11-02T13:36:25Z chore(deps): update rust-lang/crates-io-auth-action action to v1.0.6 (#17670) — 1 files, no match
- #17679 [landed] 2026-11-02T22:36:27Z test: Update https certificate failed messages (#17679) — 1 files, no match
- #17676 [landed] 2026-11-03T00:17:39Z Allow `uncommon_codepoints` in confusable test (#17676) — 1 files, no match
- #17675 [landed] 2026-11-03T20:52:16Z Clean `/out` dir before compilation  (#17675) — 3 files, no match
- #17668 [landed] 2026-11-03T21:25:31Z Link to `cargo search` result's crates.io pages (#17668) — 1 files, no match
- #17665 [landed] 2026-11-04T02:56:21Z fix(registry): handle HTTP 410/451 for missing crates (#17665) — 2 files, no match
- #17682 [landed] 2026-11-04T12:26:45Z book faq.md: remove misplaced `)` in offline section (#17682) — 1 files, no match
- #17687 [landed] 2026-11-04T21:26:50Z fix: proc-macro typo in &String -> CrateType impl (#17687) — 1 files, no match
- #17598 [landed] 2026-11-05T00:23:28Z feat(cargo-platform): implement Serialize/Deserialize for Cfg & CfgExpr (#17598) — 6 files, no match
- #17678 [landed] 2026-11-05T18:21:59Z fix(profile): preserve inherited strip  (#17678) — 2 files, no match
- #17692 [landed] 2026-11-05T22:22:33Z chore: Update libssh2-sys to 0.3.4 (#17692) — 2 files, no match
- #17698 [landed] 2026-11-07T18:12:50Z fix(lockfile): sort unused patches in Cargo.lock (#17698) — 2 files, no match
- #17697 [landed] 2026-11-07T18:15:11Z fix(schema): Improve deserialization errors and performance (#17697) — 10 files, no match
- #17700 [landed] 2026-11-08T02:33:02Z refactor(benchsuite): Port to divan (#17700) — 8 files, no match
- #17703 [landed] 2026-11-08T19:13:46Z Use trusted publishing for the home crate (#17703) — 1 files, no match
- #17699 [landed] 2026-11-09T04:41:02Z refactor(config): Pull deserialiation into the config layer (#17699) — 9 files, no match
- #17701 [landed] 2026-11-09T17:14:31Z perf(parse): Trade remote manifest diagnostic quality for performance (#17701) — 2 files, no match
- #17702 [landed] 2026-11-09T17:45:57Z fix(doc): do not suggest cargo fix for rustdoc warnings (#17702) — 2 files, no match
- #17706 [landed] 2026-11-10T01:28:09Z Reduce memory allocation in crate_type.rs (#17706) — 1 files, no match
- #17683 [landed] 2026-11-10T05:42:53Z feat(schema): Expose SBOM types (#17683) — 22 files, no match
- #17705 [landed] 2026-11-10T17:57:39Z feat(config): Expose config merging, reading, and schemas in a crate (#17705) — 136 files, no match
- #17707 [landed] 2026-11-10T21:41:54Z test: Make cross compile test work with annotate-snippets whitespace changes (#17707) — 1 files, no match
- #17711 [landed] 2026-11-11T07:52:10Z Update documentation about adding new publishable crates (#17711) — 1 files, no match
- #17709 [landed] 2026-11-11T12:33:16Z chore: bump to 0.103.0; update changelog (#17709) — 3 files, no match
- #17708 [landed] 2026-11-11T17:29:19Z feat(config): Add a generated schema file (#17708) — 7 files, no match
- #17712 [landed] 2026-11-11T21:01:05Z chore: Update annotate-snippets to 0.12.18 (#17712) — 37 files, no match
- #17710 [landed] 2026-11-11T22:44:15Z feat: OSC 8 link for package name in cargo info (#17710) — 10 files, no match
- #17713 [landed] 2026-11-12T04:57:04Z refactor: Misc cleanup while playing with config (#17713) — 11 files, no match
- #17718 [landed] 2026-11-12T17:50:44Z Unified invoked.timestamp location for compilation and build script units (#17718) — 12 files, no match
- #17719 [landed] 2026-11-12T23:03:43Z chore: fix CI errors due to 1.100 (#17719) — 3 files, no match
- #17720 [landed] 2026-11-13T01:27:08Z chore(deps): update crate-ci/typos action to v1.52.1 (#17720) — 1 files, no match
- #17726 [landed] 2026-11-13T01:28:27Z chore(deps): update actions/upload-artifact action to v7 (#17726) — 1 files, no match
- #17721 [landed] 2026-11-13T01:56:22Z chore(deps): update msrv to v1.100 (#17721) — 12 files, no match
- #17714 [landed] 2026-11-13T02:47:16Z feat(config): Iterate on config.toml's schema (#17714) — 3 files, no match
- #17725 [landed] 2026-11-13T03:26:39Z chore(deps): update actions/checkout action to v7 (#17725) — 5 files, no match
- #17724 [landed] 2026-11-13T04:36:40Z chore(deps): update taiki-e/install-action action to v2.90.3 (#17724) — 1 files, no match
- #17722 [landed] 2026-11-13T12:24:08Z chore(deps): update rust crate opener to 0.9.0 (#17722) — 2 files, no match
- #17731 [landed] 2026-11-13T14:03:30Z reference: remove implied meaning (#17731) — 1 files, no match
- #17556 [landed] 2026-11-13T18:57:47Z fix(trim-paths): sanitize absolute source paths in fingerprint (#17556) — 3 files, no match
- #17732 [landed] 2026-11-13T20:05:37Z Reworked output mtime tracking (#17732) — 9 files, no match

### 41. `rust-lang/cargo#17518@2026-11-14T02:57:45Z`
- PR: https://github.com/rust-lang/cargo/pull/17518 · removed 2026-11-14T02:57:45Z by github-merge-queue · admitted 2026-11-14T02:49:30Z · group head `35420f1c7847` · base `382ecb8707b8`
- PR files (14): `doc/book/src/guide/build-performance.md`, `doc/book/src/reference/profiles.md`, `src/workspace/profiles.rs`, `tests/testsuite/build.rs`, `tests/testsuite/build_script.rs`, `tests/testsuite/cross_compile.rs`, `tests/testsuite/features2.rs`, `tests/testsuite/profile_custom.rs`, `tests/testsuite/profile_settings.rs`, `tests/testsuite/profile_targets.rs`, `tests/testsuite/profile_trim_paths.rs`, `tests/testsuite/run.rs`, `tests/testsuite/rustc.rs`, `tests/testsuite/unit_graph.rs`
- head at attempt `030ea687f9ca` (merge-group commit parent); t_ci 2026-10-28T13:15:13Z; head at next event `2f3a5dd5cd4d`; next event {'at': '2026-11-14T13:19:33Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-14T13:19:33Z head `2f3a5dd5cd` → merged
- final: MERGED head `2f3a5dd5cd4d` merged 2026-11-14T13:52:16Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/profile_settings.rs`
- base delta to merge commit: 1 files
#### Failing jobs
- **CI / Tests Linux x86_64 beta** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43548419509/job/132305029517
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_stable_ubun" failed
  - annotation failure `.github`:5386 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::known_hosts::tests::validate_bracketed_host_with_port ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_indent ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_missing_close ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.76s

     Running tests/build-std/main.rs (target/debug/build/cargo/e71593d3d67b9601/out/build_std-e71593d3d67b9601)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/67c7163e660ca6a4/out/testsuite-67c7163e660ca6a4)
...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::explicit_target_dir_tag_not_present ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::clean_verbose ... ok
test clean::explicit_target_dir_tag_valid ... ok
...
test clean::package_cleans_all_the_things ... ok
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
... [excerpt truncated] ...
test registry::fetch_downloads_http ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test rename_deps::rename_with_dash ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::run_bins ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::run_example_autodiscover_2015 ... ok
test run::run_dylib_dep ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustc_info_cache::rustc_info_cache ... ok
...
test rustup::custom_calls_other_cargo ... ok
test rustup::typical_rustup ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::artifact_dep ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
test standard_lib::check_std ... ignored, requires nightly
```
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43548419509/job/132305029563
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_stable_ubun" failed
  - annotation failure `.github`:1198 The operation was canceled.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.61s

     Running tests\build-std\main.rs (target\debug\build\cargo/a2073351b5106d18\out\build_std-a2073351b5106d18.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/fd5c80158d933ff8\out\testsuite-fd5c80158d933ff8.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::decouple_same_target_transitive_dep_from_artifact_dep ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::build_with_no_lib ... ok
test build::build_filter_infer_profile ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43548419509/job/132305029591
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_stable_ubun" failed
  - annotation failure `.github`:2372 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/build/cargo/481360a0d3a7eb57/out/build_std-481360a0d3a7eb57)

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.69s

     Running tests/testsuite/main.rs (target/debug/build/cargo/60e284351003949b/out/testsuite-60e284351003949b)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_relative ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::clean_spec_reserved ... ok
test clean::doc_with_package_selection ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::clean_multiple_packages ... ok
test clean_legacy_layout::clean_git ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43548419509/job/132305029600
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_stable_ubun" failed
  - annotation failure `.github`:3133 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.44s

     Running tests\build-std\main.rs (target\debug\build\cargo/374ca0fe35442bd1\out\build_std-374ca0fe35442bd1.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/f9bcf8da7f4095ad\out\testsuite-f9bcf8da7f4095ad.exe)
...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
test build::cargo_compile_with_invalid_dep_rename ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_not_exists ... ok
...
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::document_only_lib ... ok
test doc::link_to_private_item ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dev_deps_with_testing ... ok
test git::dep_with_changed_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::doctest_same_name ... ok
test git::dirty_submodule ... ok
...
test git::templatedir_doesnt_cause_problems ... ok
test git::two_at_rev_instead_of_tag ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43548419509/job/132305029601
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_stable_ubun" failed
  - annotation failure `.github`:5183 The operation was canceled.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.92s

     Running tests/build-std/main.rs (target/debug/build/cargo/bf3ff88023465f41/out/build_std-bf3ff88023465f41)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/3cead65f62742a67/out/testsuite-3cead65f62742a67)
...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
...
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::clean_verbose ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_in_virtual ... ok
test patch::patch_older ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git_pull_request ... ok
test patch::patch_to_git ... ok
...
test patch::unused_git ... ok
test path::base_without_path ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test path::cargo_compile_with_root_dev_deps ... ok
test path::cargo_compile_with_root_dev_deps_with_testing ... ok
...
test profile_settings::strip_accepts_false_to_disable_strip ... ok
test profile_settings::strip_accepts_true_to_strip_symbols ... ok
test profile_settings::strip_debuginfo_for_build_script_and_proc_macro ... FAILED
test profile_settings::strip_debuginfo_without_debug ... ok
test profile_settings::strip_debuginfo_in_release ... ok
...
test registry::disallow_network_http ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::rename_dependency ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::release_short_works ... ok
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43548419509/job/132305029650
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_stable_ubun" failed
  - annotation failure `.github`:2328 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...

     Running tests\build-std\main.rs (target\debug\build\cargo/f0f392315606d534\out\build_std-f0f392315606d534.exe)
test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.87s


...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/e118aecb4f4c7b69\out\testsuite-e118aecb4f4c7b69.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::clean_multiple_packages ... ok
test clean::clean_remove_rlib_rmeta ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux aarch64 stable, Tests Linux x86_64 nightly, Tests Windows aarch64 MSVC nightly, Tests Windows aarch64 MSVC stable, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17722 (unrelated files): CI | Tests macOS aarch64 nightly | Run cargo test -p cargo, #17736 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17736 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17731: CI | conclusion | Conclusion
#### Follow-up commits (removal → next admission/merge)
- 2026-11-14T03:37:09Z force_push `db67a0fa70` parents=1 perf(compile)!: Switch dev profile to debug=lines-and-tables-only — files: `doc/book/src/guide/build-performance.md`, `doc/book/src/reference/profiles.md`, `src/workspace/profiles.rs`, `tests/testsuite/build.rs`, `tests/testsuite/build_script.rs`, `tests/testsuite/cross_compile.rs`, `tests/testsuite/features2.rs`, `tests/testsuite/profile_custom.rs`, `tests/testsuite/profile_settings.rs`, `tests/testsuite/profile_targets.rs`, `tests/testsuite/profile_trim_paths.rs`, `tests/testsuite/run.rs`, `tests/testsuite/rustc.rs`, `tests/testsuite/unit_graph.rs`
- 2026-11-14T12:46:10Z force_push `2f3a5dd5cd` parents=1 perf(compile)!: Switch dev profile to debug=lines-and-tables-only — files: `doc/book/src/guide/build-performance.md`, `doc/book/src/reference/profiles.md`, `src/workspace/profiles.rs`, `tests/testsuite/build.rs`, `tests/testsuite/build_script.rs`, `tests/testsuite/cross_compile.rs`, `tests/testsuite/features2.rs`, `tests/testsuite/profile_custom.rs`, `tests/testsuite/profile_settings.rs`, `tests/testsuite/profile_targets.rs`, `tests/testsuite/profile_trim_paths.rs`, `tests/testsuite/run.rs`, `tests/testsuite/rustc.rs`, `tests/testsuite/unit_graph.rs`
#### Later queue events
added 2026-11-14T13:19:33Z head `2f3a5dd5cd`; removed 2026-11-14T13:52:16Z merged; merged 2026-11-14T13:52:17Z
#### Comments (removal → next admission or +7 d)
- 2026-11-14T03:01:14Z **weihanglo** (MEMBER): Looks like snapshot need to be blessed again (and rebase onto master)
- 2026-11-14T03:37:13Z **rustbot** (COLLABORATOR): This PR was rebased onto a different master commit. Here's a [range-diff](https://triagebot.infra.rust-lang.org/gh-range-diff/rust-lang/cargo/31d3246e0e8d3a80d4a90b54aa48ff180adb408b..030ea687f9ca6d2d895e4c1959ba890f15e3abf6/382ecb8707b82592bb7176ba62b07590c29dee35..db67a0fa70fee8349798a6b59a9937a5f7c0841a) highlighting what actually changed. ⏎  ⏎ *Rebasing is a normal part of keeping PRs up to date, so no action is needed—this note is just to help reviewers.*
- 2026-11-14T12:46:15Z **rustbot** (COLLABORATOR): This PR was rebased onto a different master commit. Here's a [range-diff](https://triagebot.infra.rust-lang.org/gh-range-diff/rust-lang/cargo/382ecb8707b82592bb7176ba62b07590c29dee35..db67a0fa70fee8349798a6b59a9937a5f7c0841a/9dcba4a584194a497dff058c89e87b3e92364f85..2f3a5dd5cd4dee3a88251581889fcf16a52b57a6) highlighting what actually changed. ⏎  ⏎ *Rebasing is a normal part of keeping PRs up to date, so no action is needed—this note is just to help reviewers.*
#### Base since merge base (compare head…group base): ahead_by 185, 252 files
artefact matches in base files: `tests/testsuite/main.rs`, `tests/testsuite/profile_settings.rs`
#### Candidate partners (51: landed in (t_ci, group creation] + in flight ahead)
- #17608 [landed] 2026-10-28T19:44:08Z Suppress `dead_code_pub_in_binary` for library test units (#17608) — **matches: `tests/testsuite/profile_targets.rs`**
- #17675 [landed] 2026-11-03T20:52:16Z Clean `/out` dir before compilation  (#17675) — **matches: `tests/testsuite/build.rs`**
- #17678 [landed] 2026-11-05T18:21:59Z fix(profile): preserve inherited strip  (#17678) — **matches: `src/workspace/profiles.rs`**
- #17685 [landed] 2026-11-06T19:13:29Z fix: warn on a flag without a value (#17685) — **matches: `tests/testsuite/main.rs`**
- #17689 [landed] 2026-11-10T01:37:08Z fix: dont strip if any transtive dep has debuginfo on  (#17689) — **matches: `tests/testsuite/profile_settings.rs`**
- #17691 [landed] 2026-11-10T05:04:58Z fix: strip host deps whose debuginfo was weakened already (#17691) — **matches: `tests/testsuite/profile_settings.rs`**
- #17705 [landed] 2026-11-10T17:57:39Z feat(config): Expose config merging, reading, and schemas in a crate (#17705) — **matches: `src/workspace/profiles.rs`**
- #17707 [landed] 2026-11-10T21:41:54Z test: Make cross compile test work with annotate-snippets whitespace changes (#17707) — **matches: `tests/testsuite/cross_compile.rs`**
- #17712 [landed] 2026-11-11T21:01:05Z chore: Update annotate-snippets to 0.12.18 (#17712) — **matches: `tests/testsuite/build.rs`, `tests/testsuite/features2.rs`**
- #17556 [landed] 2026-11-13T18:57:47Z fix(trim-paths): sanitize absolute source paths in fingerprint (#17556) — **matches: `tests/testsuite/profile_trim_paths.rs`**
- #17732 [landed] 2026-11-13T20:05:37Z Reworked output mtime tracking (#17732) — **matches: `tests/testsuite/build_script.rs`**
- #17623 [landed] 2026-10-29T01:14:58Z perf(windows): Delay-load system DLLs that most commands don't use (#17623) — 2 files, no match
- #17664 [landed] 2026-10-30T00:35:06Z Update outdated registry function comments (#17664) — 1 files, no match
- #17666 [landed] 2026-10-30T02:43:08Z test: probe stable cargo through rustup (#17666) — 1 files, no match
- #17667 [landed] 2026-10-30T03:51:07Z chore(ci): remove Windows rustup PATH workaround (#17667) — 1 files, no match
- #17663 [landed] 2026-10-30T12:24:11Z remove deprecated tempdir (#17663) — 1 files, no match
- #17660 [landed] 2026-10-30T17:00:37Z Fix manifest schema generation: `TomlOptLevel` and `StringOrVec` (#17660) — 3 files, no match
- #17669 [landed] 2026-11-02T13:35:35Z chore(deps): update actions/deploy-pages action to v5.0.1 (#17669) — 1 files, no match
- #17670 [landed] 2026-11-02T13:36:25Z chore(deps): update rust-lang/crates-io-auth-action action to v1.0.6 (#17670) — 1 files, no match
- #17679 [landed] 2026-11-02T22:36:27Z test: Update https certificate failed messages (#17679) — 1 files, no match
- #17676 [landed] 2026-11-03T00:17:39Z Allow `uncommon_codepoints` in confusable test (#17676) — 1 files, no match
- #17668 [landed] 2026-11-03T21:25:31Z Link to `cargo search` result's crates.io pages (#17668) — 1 files, no match
- #17665 [landed] 2026-11-04T02:56:21Z fix(registry): handle HTTP 410/451 for missing crates (#17665) — 2 files, no match
- #17682 [landed] 2026-11-04T12:26:45Z book faq.md: remove misplaced `)` in offline section (#17682) — 1 files, no match
- #17687 [landed] 2026-11-04T21:26:50Z fix: proc-macro typo in &String -> CrateType impl (#17687) — 1 files, no match
- #17598 [landed] 2026-11-05T00:23:28Z feat(cargo-platform): implement Serialize/Deserialize for Cfg & CfgExpr (#17598) — 6 files, no match
- #17692 [landed] 2026-11-05T22:22:33Z chore: Update libssh2-sys to 0.3.4 (#17692) — 2 files, no match
- #17698 [landed] 2026-11-07T18:12:50Z fix(lockfile): sort unused patches in Cargo.lock (#17698) — 2 files, no match
- #17697 [landed] 2026-11-07T18:15:11Z fix(schema): Improve deserialization errors and performance (#17697) — 10 files, no match
- #17700 [landed] 2026-11-08T02:33:02Z refactor(benchsuite): Port to divan (#17700) — 8 files, no match
- #17703 [landed] 2026-11-08T19:13:46Z Use trusted publishing for the home crate (#17703) — 1 files, no match
- #17699 [landed] 2026-11-09T04:41:02Z refactor(config): Pull deserialiation into the config layer (#17699) — 9 files, no match
- #17701 [landed] 2026-11-09T17:14:31Z perf(parse): Trade remote manifest diagnostic quality for performance (#17701) — 2 files, no match
- #17702 [landed] 2026-11-09T17:45:57Z fix(doc): do not suggest cargo fix for rustdoc warnings (#17702) — 2 files, no match
- #17706 [landed] 2026-11-10T01:28:09Z Reduce memory allocation in crate_type.rs (#17706) — 1 files, no match
- #17683 [landed] 2026-11-10T05:42:53Z feat(schema): Expose SBOM types (#17683) — 22 files, no match
- #17711 [landed] 2026-11-11T07:52:10Z Update documentation about adding new publishable crates (#17711) — 1 files, no match
- #17709 [landed] 2026-11-11T12:33:16Z chore: bump to 0.103.0; update changelog (#17709) — 3 files, no match
- #17708 [landed] 2026-11-11T17:29:19Z feat(config): Add a generated schema file (#17708) — 7 files, no match
- #17710 [landed] 2026-11-11T22:44:15Z feat: OSC 8 link for package name in cargo info (#17710) — 10 files, no match
- #17713 [landed] 2026-11-12T04:57:04Z refactor: Misc cleanup while playing with config (#17713) — 11 files, no match
- #17718 [landed] 2026-11-12T17:50:44Z Unified invoked.timestamp location for compilation and build script units (#17718) — 12 files, no match
- #17719 [landed] 2026-11-12T23:03:43Z chore: fix CI errors due to 1.100 (#17719) — 3 files, no match
- #17720 [landed] 2026-11-13T01:27:08Z chore(deps): update crate-ci/typos action to v1.52.1 (#17720) — 1 files, no match
- #17726 [landed] 2026-11-13T01:28:27Z chore(deps): update actions/upload-artifact action to v7 (#17726) — 1 files, no match
- #17721 [landed] 2026-11-13T01:56:22Z chore(deps): update msrv to v1.100 (#17721) — 12 files, no match
- #17714 [landed] 2026-11-13T02:47:16Z feat(config): Iterate on config.toml's schema (#17714) — 3 files, no match
- #17725 [landed] 2026-11-13T03:26:39Z chore(deps): update actions/checkout action to v7 (#17725) — 5 files, no match
- #17724 [landed] 2026-11-13T04:36:40Z chore(deps): update taiki-e/install-action action to v2.90.3 (#17724) — 1 files, no match
- #17722 [landed] 2026-11-13T12:24:08Z chore(deps): update rust crate opener to 0.9.0 (#17722) — 2 files, no match
- #17731 [landed] 2026-11-13T14:03:30Z reference: remove implied meaning (#17731) — 1 files, no match

### 42. `rust-lang/cargo#17736@2026-11-14T14:12:48Z`
- PR: https://github.com/rust-lang/cargo/pull/17736 · removed 2026-11-14T14:12:48Z by github-merge-queue · admitted 2026-11-14T13:53:41Z · group head `e7e320f3d412` · base `38bd8c721449`
- PR files (10): `Cargo.lock`, `crates/cargo-util-config/Cargo.toml`, `crates/cargo-util-config/src/config_store.rs`, `crates/cargo-util-config/src/config_value.rs`, `crates/cargo-util-config/src/de.rs`, `crates/cargo-util-config/src/env.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/cargo-util-config/src/reader.rs`, `crates/cargo-util/src/collections.rs`, `src/context/mod.rs`
- head at attempt `80fe712bfc4a` (merge-group commit parent); t_ci 2026-11-14T12:45:56Z; head at next event `80fe712bfc4a`; next event {'at': '2026-11-14T14:15:00Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-14T14:15:00Z head `80fe712bfc` → failed_checks; 2026-11-14T16:04:31Z head `6029dbbb50` → merged
- final: MERGED head `6029dbbb50fc` merged 2026-11-14T16:37:19Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `src/lib.rs`, `src/main.rs`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/examples.rs`, `tests/testsuite/freshness_checksum.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 2 files
#### Failing jobs
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43602058633/job/132468727023
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:3543 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.87s

     Running tests\build-std\main.rs (target\debug\build\cargo/46f1447114825a09\out\build_std-46f1447114825a09.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/082b56f20726be18\out\testsuite-082b56f20726be18.exe)
...
test alt_registry::registry_and_git_dep_works ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_test_include_file ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::document_only_lib ... ok
...
test freshness_checksum::rebuild_sub_package_then_while_package ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
...
test git::dont_require_submodules_are_checked_out ... ok
test git::doctest_same_name ... ok
test git::different_user_relative_submodules ... ok
test git::fetch_downloads ... ok
test git::fetch_downloads_with_gitoxide_then_git2 ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help_alias ... ok
...
test lints_table::fail_on_invalid_tool ... ok
test lints_table::doctest_respects_lints ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43602058633/job/132468727065
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:4232 The operation was canceled.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.58s

     Running tests\build-std\main.rs (target\debug\build\cargo/89982d1950c0ee42\out\build_std-89982d1950c0ee42.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/e533dc333bc01a67\out\testsuite-e533dc333bc01a67.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_commands_with_descriptions ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::doctest_same_name ... ok
test git::dont_require_submodules_are_checked_out ... ok
test git::different_user_relative_submodules ... ok
test git::fetch_downloads ... ok
test git::fetch_downloads_with_gitoxide_then_git2 ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help_alias ... ok
...
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::not_found ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::multiple_names ... ok
test locate_project::message_format ... ok
...
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::v2_format_preserved ... ok
...
test login::default_registry_configured ... ok
test login::empty_login_token ... ok
test login::login_with_differently_sized_token ... ok
test login::login_with_no_cargo_dir ... ok
test login::invalid_login_token ... ok
...
test metabuild::metabuild_failed_build_json ... ok
test metabuild::metabuild_gated ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_json_artifact ... ok
test metabuild::metabuild_fresh ... ok
...
test package::registry_inference_ignores_unpublishable ... ok
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43602058633/job/132468727127
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:90 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::utils::test::git_version_empty ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.81s

     Running tests\build-std\main.rs (target\debug\build\cargo/db6a11cfee5bae80\out\build_std-db6a11cfee5bae80.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/b484b9d1a9d18e4f\out\testsuite-b484b9d1a9d18e4f.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::cargo_subcommand_args ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test rename_deps::rename_with_dash ... ok
test replace::multiple_specs ... ok
...
test run::quiet_config_alone ... ok
test run::print_available_targets_within_virtual_workspace ... ok
test run::run_bin_different_name ... ok
test run::release_works ... ok
test run::release_short_works ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
test sbom::simple ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
```
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43602058633/job/132468727136
  - annotation failure `.github`:5416 Process completed with exit code 101.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.55s

     Running tests\build-std\main.rs (target\debug\build\cargo/d16bcec96e64aa1f\out\build_std-d16bcec96e64aa1f.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/579f6209c2fe0739\out\testsuite-579f6209c2fe0739.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
... [excerpt truncated] ...
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::no_override_self ... ok
test replace::no_warnings_when_replace_is_used_in_another_workspace_member ... ok
...
test run::quiet_config_alone ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::release_works ... ok
test run::run_bins ... ok
...
test rustdoc::rustdoc_same_name_documents_lib ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_target ... ok
test rustdoc::rustdoc_simple ... ok
...
test sbom::artifact_dep ... ok
test rustup::typical_rustup ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_close_extra_after ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_unclosed_2 ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test standard_lib::basic ... ignored, does not work on windows-gnu
...
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43602058633/job/132468727160
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:139 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.23s

     Running tests/build-std/main.rs (target/debug/build/cargo/756d8a510283c1c3/out/build_std-756d8a510283c1c3)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/3390a9c04d0a0d20/out/testsuite-3390a9c04d0a0d20)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::dl_retry_single ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::quiet_arg_and_verbose_config ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::release_works ... ok
test run::run_bins ... ok
...
test rustdoc::rustdoc_args ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43602058633/job/132468727200
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:178 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.98s

     Running tests\build-std\main.rs (target\debug\build\cargo/8ded1f35a71e4075\out\build_std-8ded1f35a71e4075.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/5f15ba579db7c4e6\out\testsuite-5f15ba579db7c4e6.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::clean_spec_version ... ok
test clean::doc_with_package_selection ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
... [excerpt truncated] ...
...
test sbom::artifact_dep ... ok
test rustup::relative_toolchain_path_uses_proxy ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test rustup::typical_rustup ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::cargo::use_script_config ... ok
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_unclosed_1 ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test source_replacement::yank_with_default_crates_io ... ok
...
test standard_lib::check_std ... ok
test standard_lib::depend_same_as_std ... ok
test standard_lib::different_features ... ok
test standard_lib::bench ... ok
test standard_lib::doc ... ok
...
test update::update_recursive_conflicts_with_precise ... ok
test update::update_recursive ... ok
test update::update_precise_mismatched ... ok
test update::update_precise_git_revisions ... ok
test update::workspace_only ... ok
...
test yank::inline_version ... ok

test result: ok. 4442 passed; 0 failed; 25 ignored; 0 measured; 0 filtered out; finished in 627.06s

   Doc-tests cargo
```
- … 2 more failing jobs: Tests macOS aarch64 nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, cargo_deny (advisories)=success, cargo_deny (bans licenses sources)=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17518 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17518 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-14T14:15:00Z head `80fe712bfc`; removed 2026-11-14T14:42:14Z failed_checks; added 2026-11-14T16:04:31Z head `6029dbbb50`; removed 2026-11-14T16:37:18Z merged; merged 2026-11-14T16:37:19Z
#### Comments (removal → next admission or +7 d)
- 2026-11-14T14:14:54Z **weihanglo** (MEMBER): ``` ⏎ ---- freshness_checksum::modifying_and_moving stdout ---- ⏎ running `D:\a\cargo\cargo\target\debug\cargo.exe build -Zchecksum-freshness` ⏎  ⏎ thread 'freshness_checksum::modifying_and_moving' (3508) panicked at tests\testsuite\freshness_checksum.rs:226:10: ⏎  ⏎ test failed running `D:\a\cargo\cargo\target\debug\cargo.exe build -Zchecksum-freshness` ⏎ error: process exited with code 101 (expected 0) ⏎ --- stdout ⏎  ⏎ --- stderr ⏎ error: failed to run `rustc` to learn about target-specific information ⏎  ⏎ Caused by: ⏎   process didn't exit successfully: `rustc - --crate-name ___ --print=file-names --crate-type bin --crate-type rlib --crate-type dylib --crate-type cdylib --crate-type staticlib --crate-type proc-macro --print=sysroot --print=split-debuginfo --print=crate-name --print=cf
#### Base since merge base (compare head…group base): ahead_by 2, 14 files
artefact matches in base files: none
#### Candidate partners (1: landed in (t_ci, group creation] + in flight ahead)
- #17518 [landed] 2026-11-14T13:19:33Z perf(compile)!: Switch dev profile to debug=lines-and-tables-only (#17518) — 14 files, no match

### 43. `rust-lang/cargo#17736@2026-11-14T14:42:14Z`
- PR: https://github.com/rust-lang/cargo/pull/17736 · removed 2026-11-14T14:42:14Z by github-merge-queue · admitted 2026-11-14T14:15:00Z · group head `1a67966ff84c` · base `8baa927b08ee`
- PR files (10): `Cargo.lock`, `crates/cargo-util-config/Cargo.toml`, `crates/cargo-util-config/src/config_store.rs`, `crates/cargo-util-config/src/config_value.rs`, `crates/cargo-util-config/src/de.rs`, `crates/cargo-util-config/src/env.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/cargo-util-config/src/reader.rs`, `crates/cargo-util/src/collections.rs`, `src/context/mod.rs`
- head at attempt `80fe712bfc4a` (merge-group commit parent); t_ci 2026-11-14T12:45:56Z; head at next event `6029dbbb50fc`; next event {'at': '2026-11-14T16:04:31Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-14T16:04:31Z head `6029dbbb50` → merged
- final: MERGED head `6029dbbb50fc` merged 2026-11-14T16:37:19Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `src/util/network/retry.rs`, `src/util/sqlite.rs`, `tests/build-std/main.rs`, `tests/testsuite/fix.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43603878529/job/132474221066
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:139 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::known_hosts::tests::revoked ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.34s

     Running tests/build-std/main.rs (target/debug/build/cargo/3d880f3efd217495/out/build_std-3d880f3efd217495)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/597b63a6237efc42/out/testsuite-597b63a6237efc42)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_empty_package_name ... ok
...
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::dl_retry_single ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::rename_twice ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_short_works ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_json_without_unstable_options ... ok
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustc_info_cache::rustc_info_cache_with_wrappers ... ok
test rustdoc::rustdoc_same_name_documents_lib ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_indented ... ok
test script::rustc::fence_close_extra_after ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_unclosed_1 ... ok
...
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43603878529/job/132474221100
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:5070 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.01s

     Running tests\build-std\main.rs (target\debug\build\cargo/cab97b3db75d98e3\out\build_std-cab97b3db75d98e3.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/c9f5876424e8c651\out\testsuite-c9f5876424e8c651.exe)
...
test alt_registry::sparse_lockfile ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
... [excerpt truncated] ...
test patch::mismatched_version ... ok
test patch::from_config_relative ... ok
test patch::mismatched_version_from_cli_config ... ok
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::can_update_with_alt_reg ... ok
test patch::mismatched_version2 ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_older ... ok
test patch::patch_to_git_pull_request ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git ... ok
test patch::patch_walks_backwards_restricted ... ok
...
test path::cargo_compile_with_root_dev_deps ... ok
test patch::unused_git ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test path::catch_tricky_cycle ... ok
test path::current_dir_with_base ... ok
...
test registry::disallow_network_http ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test replace::invalid_semver_version ... ok
test rename_deps::rename_with_dash ... ok
test replace::different_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::missing_version ... ok
test replace::multiple_specs ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
```
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps ['Check operability of rustc invocation with argfile'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43603878529/job/132474221160
  - annotation failure `.github`:104 Process completed with exit code 101.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.43s

     Running tests\build-std\main.rs (target\debug\build\cargo/8eba3520c561d757\out\build_std-8eba3520c561d757.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/d1e7a85e23341255\out\testsuite-d1e7a85e23341255.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_repo_different_tags ... ok
... [excerpt truncated] ...
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_foo_with_bar_dependency ... ok
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_same_name_documents_lib ... ok
...
test sbom::artifact_dep ... ok
test rustup::relative_toolchain_path_uses_proxy ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test rustup::typical_rustup ... ok
test sbom::simple ... ok
...
test script::rustc::fence_indented ... ok
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_unclosed_1 ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test standard_lib::basic ... ignored, does not work on windows-gnu
...
test standard_lib::check_std ... ignored, does not work on windows-gnu
test standard_lib::depend_same_as_std ... ignored, does not work on windows-gnu
test standard_lib::different_features ... ignored, does not work on windows-gnu
test standard_lib::doc ... ignored, does not work on windows-gnu
test standard_lib::doctest ... ignored, does not work on windows-gnu
...
test update::update_precise_first_run ... ok
test update::update_recursive_conflicts_with_precise ... ok
test update::update_precise_mismatched ... ok
test update::update_recursive ... ok
test update::update_precise_git_revisions ... ok
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43603878529/job/132474221269
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:3654 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.91s

     Running tests\build-std\main.rs (target\debug\build\cargo/c7a7ceeac38217f6\out\build_std-c7a7ceeac38217f6.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/034f4a3815325af7\out\testsuite-034f4a3815325af7.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
test build::should_not_include_direct_deps_paths_in_rustc_args ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::clean_workspace_does_not_touch_non_workspace_packages ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::simple_install ... ok
test doc::bin_private_items ... ok
test directory::workspace_different_locations ... ok
test doc::crate_versions ... ok
test doc::bin_private_items_deps ... ok
...
test doc::doc_test_include_file ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::doc_workspace_open_binary_and_library ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
test freshness_checksum::script_fails_stay_dirty ... ok
...
test git::dont_require_submodules_are_checked_out ... ok
test git::doctest_same_name ... ok
test git::different_user_relative_submodules ... ok
test git::fetch_downloads ... ok
test git::fetch_downloads_with_gitoxide_then_git2 ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help_alias ... ok
...
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::not_found ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::multiple_names ... ok
test locate_project::message_format ... ok
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43603878529/job/132479473301
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, cargo_deny (advisories)=success, cargo_deny (bans licenses sources)=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17518 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17518 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
- 2026-11-14T15:30:35Z force_push `6029dbbb50` parents=1 feat(config): Expose CLI key-value parsing in ConfigStore — files: `Cargo.lock`, `crates/cargo-util-config/Cargo.toml`, `crates/cargo-util-config/src/config_store.rs`, `src/context/mod.rs`
#### Later queue events
added 2026-11-14T16:04:31Z head `6029dbbb50`; removed 2026-11-14T16:37:18Z merged; merged 2026-11-14T16:37:19Z
#### Comments (removal → next admission or +7 d)
- 2026-11-14T15:30:40Z **rustbot** (COLLABORATOR): This PR was rebased onto a different master commit. Here's a [range-diff](https://triagebot.infra.rust-lang.org/gh-range-diff/rust-lang/cargo/9dcba4a584194a497dff058c89e87b3e92364f85..80fe712bfc4a123a31c75293e4ab382a9ba8c547/8baa927b08ee91d1f99657f38dc6e05fa8b3ce8a..6029dbbb50fc18cde7d2ceaee6300b55362453bc) highlighting what actually changed. ⏎  ⏎ *Rebasing is a normal part of keeping PRs up to date, so no action is needed—this note is just to help reviewers.*
#### Base since merge base (compare head…group base): ahead_by 4, 16 files
artefact matches in base files: none
#### Candidate partners (3: landed in (t_ci, group creation] + in flight ahead)
- #17723 [in_flight]   — **matches: `Cargo.lock`**
- #17723 [landed] 2026-11-14T14:06:13Z chore(deps): update rust crate rusqlite to 0.42.0 (#17723) — **matches: `Cargo.lock`**
- #17518 [landed] 2026-11-14T13:19:33Z perf(compile)!: Switch dev profile to debug=lines-and-tables-only (#17518) — 14 files, no match

### 44. `rust-lang/cargo#17742@2026-11-15T15:56:48Z`
- PR: https://github.com/rust-lang/cargo/pull/17742 · removed 2026-11-15T15:56:48Z by github-merge-queue · admitted 2026-11-15T15:25:51Z · group head `90071390b75a` · base `930d19d31c30`
- PR files (6): `crates/cargo-util-config/src/schema.rs`, `src/context/mod.rs`, `src/context/path.rs`, `src/ops/common_for_install_and_uninstall.rs`, `src/util/auth/mod.rs`, `tests/testsuite/config.rs`
- head at attempt `370f1ca9969a` (merge-group commit parent); t_ci 2026-11-15T03:09:22Z; head at next event `370f1ca9969a`; next event {'at': '2026-11-15T17:06:00Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-15T17:06:00Z head `370f1ca996` → failed_checks; 2026-11-15T17:27:10Z head `370f1ca996` → merged
- final: MERGED head `370f1ca9969a` merged 2026-11-15T18:01:51Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `linkchecker/Cargo.toml`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / docs** [failure, attempt 1] failed steps ['Run linkchecker.sh'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43729861034/job/132859706962
  - annotation failure `.github`:42 Process completed with exit code 101.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
  MDBOOK_VERSION: 0.5.1
##[endgroup]
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
Cleaning old directories...
Downloading linkchecker source...
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100 152.9k 100 152.9k   0      0  1.12M      0                              0
100 152.9k 100 152.9k   0      0  1.12M      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
100    280 100    280   0      0   8656      0                              0
100    280 100    280   0      0   8649      0                              0
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

...
 INFO HTML book written to `/home/runner/work/cargo/cargo/target/../doc/book/book`
Running linkchecker on "linkcheck"...
error: invalid key-value pair, expected key
 --> linkchecker/Cargo.toml:1:1
  |
1 | {"message":"API rate limit exceeded for 135.237.158.32. (But here's the good news: Authenticated requests get a higher rate limit. Ch...
  | ^
##[error]Process completed with exit code 101.
Post job cleanup.
[command]/usr/bin/git version
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43729861034/job/132868246169
  - annotation failure `.github`:171 Process completed with exit code 1.
  - annotation notice `.github`:1 "The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026. For more information, see https://github.com/actions/runner-images/issues/14748"
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-15T17:06:00Z head `370f1ca996`; removed 2026-11-15T17:25:16Z failed_checks; added 2026-11-15T17:27:10Z head `370f1ca996`; removed 2026-11-15T18:01:50Z merged; merged 2026-11-15T18:01:51Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 3, 10 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 45. `rust-lang/cargo#17742@2026-11-15T17:25:16Z`
- PR: https://github.com/rust-lang/cargo/pull/17742 · removed 2026-11-15T17:25:16Z by github-merge-queue · admitted 2026-11-15T17:06:00Z · group head `9e5ad47ebaaf` · base `930d19d31c30`
- PR files (6): `crates/cargo-util-config/src/schema.rs`, `src/context/mod.rs`, `src/context/path.rs`, `src/ops/common_for_install_and_uninstall.rs`, `src/util/auth/mod.rs`, `tests/testsuite/config.rs`
- head at attempt `370f1ca9969a` (merge-group commit parent); t_ci 2026-11-15T03:09:22Z; head at next event `370f1ca9969a`; next event {'at': '2026-11-15T17:27:10Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-15T17:27:10Z head `370f1ca996` → merged
- final: MERGED head `370f1ca9969a` merged 2026-11-15T18:01:51Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/resolve.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/lib.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/registry.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Fetch smoke test'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43739203927/job/132888416695
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:44 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/build/cargo/5add813c54ca6d36/out/build_std-5add813c54ca6d36)

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.39s


...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test clean::clean_spec_reserved ... ok
test clean::doc_with_package_selection ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_support
...
test crates/cargo-test-support/src/lib.rs - t (line 70) ... ok

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.92s; merged doctests compilation took 0.89s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.45s; merged doctests compilation took 0.43s
...
test crates/cargo-util-config/src/lib.rs - (line 11) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 1.64s; merged doctests compilation took 1.61s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.51s; merged doctests compilation took 0.49s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
```
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43739203927/job/132888416907
  - annotation failure `.github`:5380 Process completed with exit code 101.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.03s

     Running tests\build-std\main.rs (target\debug\build\cargo/8eba3520c561d757\out\build_std-8eba3520c561d757.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/d1e7a85e23341255\out\testsuite-d1e7a85e23341255.exe)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_artifact_and_no_artifact_dep_to_same_package_within_the_same_dep_category ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::clean_spec_reserved ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
... [excerpt truncated] ...
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_same_name_documents_lib ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_target ... ok
...
test sbom::artifact_dep ... ok
test rustup::typical_rustup ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::cargo::warning_without_edition ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_unclosed_1 ... ok
test script::rustc::fence_unclosed_2 ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test standard_lib::basic ... ignored, does not work on windows-gnu
...
test standard_lib::check_std ... ignored, does not work on windows-gnu
test standard_lib::depend_same_as_std ... ignored, does not work on windows-gnu
test standard_lib::different_features ... ignored, does not work on windows-gnu
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43739203927/job/132888416957
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:106 The operation was canceled.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.03s

     Running tests\build-std\main.rs (target\debug\build\cargo/e896ba547330f562\out\build_std-e896ba547330f562.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/75983b0a9623f5f5\out\testsuite-75983b0a9623f5f5.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::lots_of_names ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_short_works ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test sbom::artifact_dep ... ok
test sbom::simple ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
test sbom::warn_without_passing_unstable_flag ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43739203927/job/132888416960
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:4108 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.45s

     Running tests\build-std\main.rs (target\debug\build\cargo/c7a7ceeac38217f6\out\build_std-c7a7ceeac38217f6.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/034f4a3815325af7\out\testsuite-034f4a3815325af7.exe)
...
test alt_registry::registry_and_git_dep_works ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
... [excerpt truncated] ...
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
...
test git::dont_require_submodules_are_checked_out ... ok
test git::dirty_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::doctest_same_name ... ok
test git::fetch_downloads ... ok
...
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::tracks_sizes ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test help::help_alias ... ok
test help::help ... ok
...
test local_registry::interdependent ... ok
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::not_found ... ok
test local_registry::multiple_names ... ok
...
test lockfile_compat::oldest_lockfile_still_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::v2_format_preserved ... ok
...
test login::default_registry_configured ... ok
test login::empty_login_token ... ok
test login::login_with_differently_sized_token ... ok
test login::invalid_login_token ... ok
test login::login_with_no_cargo_dir ... ok
...
test metabuild::metabuild_basic ... ok
test metabuild::metabuild_gated ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_fresh ... ok
test metabuild::metabuild_json_artifact ... ok
...
test package::relative_license_include_collision ... ok
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43739203927/job/132888417013
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:5059 The operation was canceled.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.93s

     Running tests\build-std\main.rs (target\debug\build\cargo/4a39e9251255a56f\out\build_std-4a39e9251255a56f.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/e627b585989796bf\out\testsuite-e627b585989796bf.exe)
...
test alt_registry::sparse_lockfile ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::find_closest_dont_correct_nonsense ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::multiple_installs ... ok
... [excerpt truncated] ...
test patch::mismatched_version_from_cli_config ... ok
test patch::mismatched_version2 ... ok
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::can_update_with_alt_reg ... ok
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_same_version ... ok
test patch::patch_older ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git_pull_request ... ok
test patch::patch_to_git ... ok
...
test path::base_without_path ... ok
test patch::unused_git ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test path::cargo_compile_with_root_dev_deps ... ok
test path::catch_tricky_cycle ... ok
...
test registry::disallow_network_git ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test rename_deps::rename_with_dash ... ok
test replace::multiple_specs ... ok
...
test run::quiet_config_and_verbose_config ... ok
test run::print_available_targets_within_virtual_workspace ... ok
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/43739203927/job/132888417050
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:567 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/build/cargo/3d880f3efd217495/out/build_std-3d880f3efd217495)

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.90s


...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/597b63a6237efc42/out/testsuite-597b63a6237efc42)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_credential_wincred
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_platform
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_support
...
   Doc-tests cargo_util

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.66s; merged doctests compilation took 0.64s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.31s; merged doctests compilation took 0.30s
...
   Doc-tests cargo_util_schemas

```
- … 2 more failing jobs: Tests Windows aarch64 MSVC stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-15T17:27:10Z head `370f1ca996`; removed 2026-11-15T18:01:50Z merged; merged 2026-11-15T18:01:51Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 3, 10 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 46. `rust-lang/cargo#17620@2026-11-19T13:55:24Z`
- PR: https://github.com/rust-lang/cargo/pull/17620 · removed 2026-11-19T13:55:24Z by github-merge-queue · admitted 2026-11-19T13:35:33Z · group head `c64e0116d778` · base `e35351676760`
- PR files (2): `src/compiler/build_context/target_info.rs`, `src/compiler/build_runner/compilation_files.rs`
- head at attempt `b5ba72bcaa5d` (merge-group commit parent); t_ci 2026-10-22T09:19:50Z; head at next event `b5ba72bcaa5d`; next event {'at': '2026-11-20T14:02:54Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-20T14:02:54Z head `b5ba72bcaa` → failed_checks; 2026-11-20T14:28:17Z head `b5ba72bcaa` → merged
- final: MERGED head `b5ba72bcaa5d` merged 2026-11-20T15:02:30Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/global_cache_tracker.rs`, `benches/resolve.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/registry.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `credential/cargo-credential/src/lib.rs`, `credential/cargo-credential/src/secret.rs`, `src/bin/capture-last-use.rs`, `src/main.rs`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/testsuite/lints/unused_dependencies.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 17 files
#### Failing jobs
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44535039178/job/135598084698
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:39 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.45s

     Running tests\build-std\main.rs (target\debug\build\cargo/b92f899c4e0d501c\out\build_std-b92f899c4e0d501c.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/10be8115c231e0e3\out\testsuite-10be8115c231e0e3.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::concurrent_installs ... ok
... [excerpt truncated] ...

all doctests ran in 1.46s; merged doctests compilation took 1.44s
...
test crates\cargo-util-schemas\src\core\package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.44s; merged doctests compilation took 0.42s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
test crates\crates-io\lib.rs - Registry<T>::new_handle (line 216) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.38s; merged doctests compilation took 0.36s
...
test crates\home\src\lib.rs - home_dir (line 39) ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

all doctests ran in 0.30s; merged doctests compilation took 0.28s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests rustfix
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

##[group]Run cargo test -p build-rs -F unstable
...
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44535039178/job/135598084704
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:4098 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.99s

     Running tests\build-std\main.rs (target\debug\build\cargo/05edea5858652d82\out\build_std-05edea5858652d82.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/3910947f8b5f5548\out\testsuite-3910947f8b5f5548.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::doc_lib_true ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
... [excerpt truncated] ...
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dont_require_submodules_are_checked_out ... ok
test git::dirty_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::doctest_same_name ... ok
test git::fetch_downloads ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help_alias ... ok
...
test local_registry::not_found ... ok
test local_registry::multiple_names ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test locate_project::message_format ... ok
test locate_project::nested_independent_workspace ... ok
...
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::v2_format_preserved ... ok
test lockfile_compat::v3_and_git ... ok
...
test lockfile_path::config_install_ignores_lock_file_path ... ok
test login::empty_login_token ... ok
test login::login_with_differently_sized_token ... ok
test login::login_with_no_cargo_dir ... ok
test login::invalid_login_token ... ok
...
test messages::deduplicate_messages_basic ... ok
test metabuild::metabuild_basic ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_gated ... ok
test metabuild::metabuild_failed_build_json ... ok
...
test package::registry_inference_ignores_unpublishable ... ok
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Clear test output'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44535039178/job/135598084763
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:15 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.53s

     Running tests\build-std\main.rs (target\debug\build\cargo/7bccc2c73bc4388f\out\build_std-7bccc2c73bc4388f.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/503f5010d223c649\out\testsuite-503f5010d223c649.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test aaa_trigger_cross_compile_disabled_check ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dir::avoid_build_scripts ... ok
test artifact_dir::removed_out_dir_flag ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dir::dynamic_library_with_debug ... ok
test artifact_dir::rlib_with_debug ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::full_did_you_mean ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test concurrent::concurrent_installs ... ok
test collisions::collision_doc_target ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
... [excerpt truncated] ...
test path::catch_tricky_cycle ... ok
...
test registry::disallow_network_http ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::lots_of_names ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
test run::run_bin_example ... ok
test run::run_example_autodiscover_2015 ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Fetch smoke test'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44535039178/job/135598084773
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:42 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::utils::test::git_version_empty ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.82s
     Running tests/build-std/main.rs (target/debug/build/cargo/5b5974077865d16b/out/build_std-5b5974077865d16b)

...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/e6ae3c410ccfb6d0/out/testsuite-e6ae3c410ccfb6d0)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::clean_verbose ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_support
...
   Doc-tests cargo_util

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.75s; merged doctests compilation took 0.73s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.33s; merged doctests compilation took 0.32s
...
test crates/cargo-util-config/src/lib.rs - (line 11) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 1.25s; merged doctests compilation took 1.23s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.27s; merged doctests compilation took 0.27s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44535039178/job/135598084808
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:516 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...

     Running tests/build-std/main.rs (target/debug/build/cargo/2242ef4a031dea87/out/build_std-2242ef4a031dea87)
test result: ok. 190 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.53s


...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running unittests src/main.rs (target/debug/build/xtask-stale-label/30287d48c09a1be4/out/xtask_stale_label-30287d48c09a1be4)
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests build_rs
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests build_rs_test_lib
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_credential
...
test credential/cargo-credential/src/secret.rs - secret::Secret<&'_T>::to_owned (line 65) ... ok

test result: ok. 3 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.01s


...
test credential/cargo-credential/src/lib.rs - (line 39) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.25s; merged doctests compilation took 0.24s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

```
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44535039178/job/135598084969
  - annotation failure `.github`:5375 Process completed with exit code 101.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.58s

     Running tests\build-std\main.rs (target\debug\build\cargo/5d58f20aa783f0ac\out\build_std-5d58f20aa783f0ac.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/c1d00c727254c3de\out\testsuite-c1d00c727254c3de.exe)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::explicit_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
...
test concurrent::concurrent_installs ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
... [excerpt truncated] ...
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
test run::run_bin_example ... ok
test run::run_example_autodiscover_2015 ... ok
...
test rustdoc::rustdoc_same_name_documents_lib ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_target ... ok
test rustdoc::rustdoc_simple ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ok
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_unclosed_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_unclosed_2 ... ok
test script::rustc::fence_unclosed_3 ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test standard_lib::basic ... ignored, does not work on windows-gnu
...
test standard_lib::check_std ... ignored, does not work on windows-gnu
test standard_lib::depend_same_as_std ... ignored, does not work on windows-gnu
```
- … 2 more failing jobs: Tests Windows aarch64 MSVC nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-20T14:02:54Z head `b5ba72bcaa`; removed 2026-11-20T14:26:53Z failed_checks; added 2026-11-20T14:28:17Z head `b5ba72bcaa`; merged 2026-11-20T15:02:30Z; removed 2026-11-20T15:02:30Z merged
#### Comments (removal → next admission or +7 d)
- 2026-11-20T13:52:55Z **madsmtm** (MEMBER): Hmm, I can't see why the CI failure would be the fault of this PR? Maybe spurious, can you retry?
#### Base since merge base (compare head…group base): ahead_by 315, 300 files (truncated at 300)
artefact matches in base files: `benches/benchsuite/benches/global_cache_tracker.rs`, `benches/benchsuite/benches/resolve.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/semver-check/src/main.rs`, `crates/xtask-build-man/src/main.rs`, `credential/cargo-credential/src/lib.rs`, `src/lib.rs`, `src/util/network/retry.rs`, `tests/testsuite/lints/unused_dependencies.rs`, `tests/testsuite/main.rs`
#### Candidate partners (88: landed in (t_ci, group creation] + in flight ahead)
- #17625 [landed] 2026-10-23T14:08:28Z Fix unused dep annotation (#17625) — **matches: `tests/testsuite/lints/unused_dependencies.rs`**
- #17578 [landed] 2026-10-23T17:52:05Z Update gix to 0.90.0 and adapt Git error recovery (#17578) — **matches: `src/util/network/retry.rs`**
- #17640 [landed] 2026-10-25T01:26:58Z refactor(help): embed man pages without a tarball  (#17640) — **matches: `crates/xtask-build-man/src/main.rs`**
- #17666 [landed] 2026-10-30T02:43:08Z test: probe stable cargo through rustup (#17666) — **matches: `crates/cargo-test-macro/src/lib.rs`**
- #17685 [landed] 2026-11-06T19:13:29Z fix: warn on a flag without a value (#17685) — **matches: `tests/testsuite/main.rs`**
- #17700 [landed] 2026-11-08T02:33:02Z refactor(benchsuite): Port to divan (#17700) — **matches: `benches/benchsuite/benches/global_cache_tracker.rs`, `benches/benchsuite/benches/resolve.rs`**
- #17705 [landed] 2026-11-10T17:57:39Z feat(config): Expose config merging, reading, and schemas in a crate (#17705) — **matches: `crates/cargo-util-config/src/lib.rs`, `src/lib.rs`**
- #17736 [landed] 2026-11-14T16:04:31Z fix(config)!: Polish the API (#17736) — **matches: `crates/cargo-util-config/src/lib.rs`**
- #17728 [landed] 2026-11-16T16:09:54Z refactor: modernize with 1.100 API (#17728) — **matches: `crates/semver-check/src/main.rs`**
- #17750 [landed] 2026-11-17T12:14:45Z refactor(credential)!: replace time with `jiff@1.0` (#17750) — **matches: `credential/cargo-credential/src/lib.rs`**
- #17621 [landed] 2026-10-22T21:44:46Z fix!: stop uplifting rlibs on nightly  (#17621) — 7 files, no match
- #17632 [landed] 2026-10-23T20:42:20Z Change `build_rs::input::cargo_cfg_target_env` to return `Option` (#17632) — 4 files, no match
- #17631 [landed] 2026-10-23T20:45:45Z feat(timings): peak memory as a column in unit table (#17631) — 3 files, no match
- #17633 [landed] 2026-10-23T21:50:32Z chore: replace `cfg(any())` with `cfg(false)` (#17633) — 4 files, no match
- #17636 [landed] 2026-10-23T22:04:58Z build-rs: rename `cargo_target_family` to `cargo_cfg_target_family` (#17636) — 1 files, no match
- #17637 [landed] 2026-10-24T12:15:54Z use build-rs for buildscripts (#17637) — 5 files, no match
- #17624 [landed] 2026-10-24T14:00:54Z fix: exclude abspath of path deps from `-Cmetadata` hash (#17624) — 4 files, no match
- #17638 [landed] 2026-10-24T14:56:44Z refactor(cargo-test-support): remove build.rs (#17638) — 5 files, no match
- #17549 [landed] 2026-10-26T22:51:44Z docs(hints): write mostly-unused docs as end-user documentation (#17549) — 1 files, no match
- #17644 [landed] 2026-10-26T22:55:00Z docs: use latest `resolver` and `edition` in examples (#17644) — 3 files, no match
- #17641 [landed] 2026-10-27T13:54:39Z Warn about conflicting proc-macro manifest settings (#17641) — 2 files, no match
- #17608 [landed] 2026-10-28T19:44:08Z Suppress `dead_code_pub_in_binary` for library test units (#17608) — 3 files, no match
- #17623 [landed] 2026-10-29T01:14:58Z perf(windows): Delay-load system DLLs that most commands don't use (#17623) — 2 files, no match
- #17664 [landed] 2026-10-30T00:35:06Z Update outdated registry function comments (#17664) — 1 files, no match
- #17667 [landed] 2026-10-30T03:51:07Z chore(ci): remove Windows rustup PATH workaround (#17667) — 1 files, no match
- #17663 [landed] 2026-10-30T12:24:11Z remove deprecated tempdir (#17663) — 1 files, no match
- #17660 [landed] 2026-10-30T17:00:37Z Fix manifest schema generation: `TomlOptLevel` and `StringOrVec` (#17660) — 3 files, no match
- #17669 [landed] 2026-11-02T13:35:35Z chore(deps): update actions/deploy-pages action to v5.0.1 (#17669) — 1 files, no match
- #17670 [landed] 2026-11-02T13:36:25Z chore(deps): update rust-lang/crates-io-auth-action action to v1.0.6 (#17670) — 1 files, no match
- #17679 [landed] 2026-11-02T22:36:27Z test: Update https certificate failed messages (#17679) — 1 files, no match
- #17676 [landed] 2026-11-03T00:17:39Z Allow `uncommon_codepoints` in confusable test (#17676) — 1 files, no match
- #17675 [landed] 2026-11-03T20:52:16Z Clean `/out` dir before compilation  (#17675) — 3 files, no match
- #17668 [landed] 2026-11-03T21:25:31Z Link to `cargo search` result's crates.io pages (#17668) — 1 files, no match
- #17665 [landed] 2026-11-04T02:56:21Z fix(registry): handle HTTP 410/451 for missing crates (#17665) — 2 files, no match
- #17682 [landed] 2026-11-04T12:26:45Z book faq.md: remove misplaced `)` in offline section (#17682) — 1 files, no match
- #17687 [landed] 2026-11-04T21:26:50Z fix: proc-macro typo in &String -> CrateType impl (#17687) — 1 files, no match
- #17598 [landed] 2026-11-05T00:23:28Z feat(cargo-platform): implement Serialize/Deserialize for Cfg & CfgExpr (#17598) — 6 files, no match
- #17678 [landed] 2026-11-05T18:21:59Z fix(profile): preserve inherited strip  (#17678) — 2 files, no match
- #17692 [landed] 2026-11-05T22:22:33Z chore: Update libssh2-sys to 0.3.4 (#17692) — 2 files, no match
- #17698 [landed] 2026-11-07T18:12:50Z fix(lockfile): sort unused patches in Cargo.lock (#17698) — 2 files, no match
- #17697 [landed] 2026-11-07T18:15:11Z fix(schema): Improve deserialization errors and performance (#17697) — 10 files, no match
- #17703 [landed] 2026-11-08T19:13:46Z Use trusted publishing for the home crate (#17703) — 1 files, no match
- #17699 [landed] 2026-11-09T04:41:02Z refactor(config): Pull deserialiation into the config layer (#17699) — 9 files, no match
- #17701 [landed] 2026-11-09T17:14:31Z perf(parse): Trade remote manifest diagnostic quality for performance (#17701) — 2 files, no match
- #17702 [landed] 2026-11-09T17:45:57Z fix(doc): do not suggest cargo fix for rustdoc warnings (#17702) — 2 files, no match
- #17706 [landed] 2026-11-10T01:28:09Z Reduce memory allocation in crate_type.rs (#17706) — 1 files, no match
- #17689 [landed] 2026-11-10T01:37:08Z fix: dont strip if any transtive dep has debuginfo on  (#17689) — 2 files, no match
- #17691 [landed] 2026-11-10T05:04:58Z fix: strip host deps whose debuginfo was weakened already (#17691) — 2 files, no match
- #17683 [landed] 2026-11-10T05:42:53Z feat(schema): Expose SBOM types (#17683) — 22 files, no match
- #17707 [landed] 2026-11-10T21:41:54Z test: Make cross compile test work with annotate-snippets whitespace changes (#17707) — 1 files, no match
- #17711 [landed] 2026-11-11T07:52:10Z Update documentation about adding new publishable crates (#17711) — 1 files, no match
- #17709 [landed] 2026-11-11T12:33:16Z chore: bump to 0.103.0; update changelog (#17709) — 3 files, no match
- #17708 [landed] 2026-11-11T17:29:19Z feat(config): Add a generated schema file (#17708) — 7 files, no match
- #17712 [landed] 2026-11-11T21:01:05Z chore: Update annotate-snippets to 0.12.18 (#17712) — 37 files, no match
- #17710 [landed] 2026-11-11T22:44:15Z feat: OSC 8 link for package name in cargo info (#17710) — 10 files, no match
- #17713 [landed] 2026-11-12T04:57:04Z refactor: Misc cleanup while playing with config (#17713) — 11 files, no match
- #17718 [landed] 2026-11-12T17:50:44Z Unified invoked.timestamp location for compilation and build script units (#17718) — 12 files, no match
- #17719 [landed] 2026-11-12T23:03:43Z chore: fix CI errors due to 1.100 (#17719) — 3 files, no match
- #17720 [landed] 2026-11-13T01:27:08Z chore(deps): update crate-ci/typos action to v1.52.1 (#17720) — 1 files, no match
- #17726 [landed] 2026-11-13T01:28:27Z chore(deps): update actions/upload-artifact action to v7 (#17726) — 1 files, no match
- … 28 more candidates without file matches

### 47. `rust-lang/cargo#17620@2026-11-20T14:26:53Z`
- PR: https://github.com/rust-lang/cargo/pull/17620 · removed 2026-11-20T14:26:53Z by github-merge-queue · admitted 2026-11-20T14:02:54Z · group head `790f2fe42ab0` · base `9ae79c984e55`
- PR files (2): `src/compiler/build_context/target_info.rs`, `src/compiler/build_runner/compilation_files.rs`
- head at attempt `b5ba72bcaa5d` (merge-group commit parent); t_ci 2026-10-22T09:19:50Z; head at next event `b5ba72bcaa5d`; next event {'at': '2026-11-20T14:28:17Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-20T14:28:17Z head `b5ba72bcaa` → merged
- final: MERGED head `b5ba72bcaa5d` merged 2026-11-20T15:02:30Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/global_cache_tracker.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/bin/capture-last-use.rs`, `tests/build-std/main.rs`, `tests/testsuite/glob_targets.rs`, `tests/testsuite/main.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44749776224/job/136334325197
  - annotation failure `.github`:5420 Process completed with exit code 101.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.52s

     Running tests\build-std\main.rs (target\debug\build\cargo/4af1b2a3e07fd53c\out\build_std-4af1b2a3e07fd53c.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/f3f83894a21d0014\out\testsuite-f3f83894a21d0014.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_commands_with_descriptions ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
... [excerpt truncated] ...
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::print_available_targets_within_virtual_workspace ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::release_works ... ok
test run::run_bins ... ok
...
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_same_name_documents_lib ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_target ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::escape_hyphens_nonleading_2 ... ok
test script::rustc::escape_hyphens_nonleading_3 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_unclosed_1 ... ok
test script::rustc::fence_too_many_dashes ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test standard_lib::basic ... ignored, does not work on windows-gnu
...
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44749776224/job/136334325268
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:4970 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.81s

     Running tests\build-std\main.rs (target\debug\build\cargo/bf7828a7af26e098\out\build_std-bf7828a7af26e098.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/a73958ad98ef2877\out\testsuite-a73958ad98ef2877.exe)
...
test alt_registry::registry_and_git_dep_works ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
... [excerpt truncated] ...
test patch::mismatched_version_from_cli_config ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::mismatched_version2 ... ok
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_older ... ok
test patch::patch_to_git_pull_request ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git ... ok
test patch::patch_walks_backwards_restricted ... ok
...
test path::cargo_compile_with_root_dev_deps ... ok
test patch::unused_git ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test path::catch_tricky_cycle ... ok
test path::cargo_compile_with_root_dev_deps_with_testing ... ok
...
test registry::disallow_network_http ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::lots_of_names ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_warnings_when_replace_is_used_in_another_workspace_member ... ok
...
test run::print_available_targets_within_virtual_workspace ... ok
test run::release_short_works ... ok
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Fetch smoke test'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44749776224/job/136334325290
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:19 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.30s

     Running tests\build-std\main.rs (target\debug\build\cargo/43933d4d341382f3\out\build_std-43933d4d341382f3.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/7c496e5d08c6a3fe\out\testsuite-7c496e5d08c6a3fe.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_features_for_shared_dependency ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...

all doctests ran in 1.79s; merged doctests compilation took 1.76s
...
test crates\cargo-util-schemas\src\core\package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.55s; merged doctests compilation took 0.52s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
test crates\crates-io\lib.rs - Registry<T>::new_handle (line 216) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.47s; merged doctests compilation took 0.45s
...
test crates\home\src\lib.rs - home_dir (line 39) ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

all doctests ran in 0.40s; merged doctests compilation took 0.36s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests rustfix
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

##[group]Run cargo test -p build-rs -F unstable
...
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44749776224/job/136334325413
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:4678 The operation was canceled.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 191 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.00s

     Running tests\build-std\main.rs (target\debug\build\cargo/4c1f2a43d80418ea\out\build_std-4c1f2a43d80418ea.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/3fba14e32a07c236\out\testsuite-3fba14e32a07c236.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::clean_workspace_does_not_touch_non_workspace_packages ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
... [excerpt truncated] ...
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::v2_format_preserved ... ok
test lockfile_compat::v3_and_git ... ok
...
test login::default_registry_configured ... ok
test login::empty_login_token ... ok
test login::login_with_differently_sized_token ... ok
test login::login_with_no_cargo_dir ... ok
test login::invalid_login_token ... ok
...
test messages::deduplicate_messages_basic ... ok
test metabuild::metabuild_basic ... ok
test messages::deduplicate_messages_mismatched_warnings ... ok
test metabuild::metabuild_gated ... ok
test metabuild::metabuild_failed_build_json ... ok
...
test package::registry_inference_ignores_unpublishable ... ok
test package::relative_license_include_collision ... ok
test package::registry_not_inferred_because_of_mismatch ... ok
test package::registry_not_inferred_because_of_conflict ... ok
test package::repackage_smaller_crate_has_trailing_garbage ... ok
...
test package::workspace_with_local_deps_list ... ok
test package::workspace_with_local_deps_alternative_index ... ok
test package::workspace_with_local_deps_index_mismatch ... ok
test package::workspace_with_local_deps_packaging_one_bin_fails ... ok
test package::workspace_with_local_deps ... ok
...
test patch::canonicalize_a_bunch ... ok
test patch::from_manifest_empty ... ok
test patch::mismatched_version ... ok
test patch::from_config_relative ... ok
test patch::mismatched_version_from_cli_config ... ok
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::can_update_with_alt_reg ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::mismatched_version2 ... ok
```
- **CI / conclusion** [failure, attempt 1] failed steps ['Conclusion'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/44749776224/job/136346982120
  - annotation failure `.github`:171 Process completed with exit code 1.
```text
}
false
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
none
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-20T14:28:17Z head `b5ba72bcaa`; merged 2026-11-20T15:02:30Z; removed 2026-11-20T15:02:30Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 350, 300 files (truncated at 300)
artefact matches in base files: `benches/benchsuite/benches/global_cache_tracker.rs`, `src/lib.rs`, `tests/testsuite/main.rs`
#### Candidate partners (94: landed in (t_ci, group creation] + in flight ahead)
- #17685 [landed] 2026-11-06T19:13:29Z fix: warn on a flag without a value (#17685) — **matches: `tests/testsuite/main.rs`**
- #17700 [landed] 2026-11-08T02:33:02Z refactor(benchsuite): Port to divan (#17700) — **matches: `benches/benchsuite/benches/global_cache_tracker.rs`**
- #17705 [landed] 2026-11-10T17:57:39Z feat(config): Expose config merging, reading, and schemas in a crate (#17705) — **matches: `src/lib.rs`**
- #17621 [landed] 2026-10-22T21:44:46Z fix!: stop uplifting rlibs on nightly  (#17621) — 7 files, no match
- #17625 [landed] 2026-10-23T14:08:28Z Fix unused dep annotation (#17625) — 3 files, no match
- #17578 [landed] 2026-10-23T17:52:05Z Update gix to 0.90.0 and adapt Git error recovery (#17578) — 10 files, no match
- #17632 [landed] 2026-10-23T20:42:20Z Change `build_rs::input::cargo_cfg_target_env` to return `Option` (#17632) — 4 files, no match
- #17631 [landed] 2026-10-23T20:45:45Z feat(timings): peak memory as a column in unit table (#17631) — 3 files, no match
- #17633 [landed] 2026-10-23T21:50:32Z chore: replace `cfg(any())` with `cfg(false)` (#17633) — 4 files, no match
- #17636 [landed] 2026-10-23T22:04:58Z build-rs: rename `cargo_target_family` to `cargo_cfg_target_family` (#17636) — 1 files, no match
- #17637 [landed] 2026-10-24T12:15:54Z use build-rs for buildscripts (#17637) — 5 files, no match
- #17624 [landed] 2026-10-24T14:00:54Z fix: exclude abspath of path deps from `-Cmetadata` hash (#17624) — 4 files, no match
- #17638 [landed] 2026-10-24T14:56:44Z refactor(cargo-test-support): remove build.rs (#17638) — 5 files, no match
- #17640 [landed] 2026-10-25T01:26:58Z refactor(help): embed man pages without a tarball  (#17640) — 6 files, no match
- #17549 [landed] 2026-10-26T22:51:44Z docs(hints): write mostly-unused docs as end-user documentation (#17549) — 1 files, no match
- #17644 [landed] 2026-10-26T22:55:00Z docs: use latest `resolver` and `edition` in examples (#17644) — 3 files, no match
- #17641 [landed] 2026-10-27T13:54:39Z Warn about conflicting proc-macro manifest settings (#17641) — 2 files, no match
- #17608 [landed] 2026-10-28T19:44:08Z Suppress `dead_code_pub_in_binary` for library test units (#17608) — 3 files, no match
- #17623 [landed] 2026-10-29T01:14:58Z perf(windows): Delay-load system DLLs that most commands don't use (#17623) — 2 files, no match
- #17664 [landed] 2026-10-30T00:35:06Z Update outdated registry function comments (#17664) — 1 files, no match
- #17666 [landed] 2026-10-30T02:43:08Z test: probe stable cargo through rustup (#17666) — 1 files, no match
- #17667 [landed] 2026-10-30T03:51:07Z chore(ci): remove Windows rustup PATH workaround (#17667) — 1 files, no match
- #17663 [landed] 2026-10-30T12:24:11Z remove deprecated tempdir (#17663) — 1 files, no match
- #17660 [landed] 2026-10-30T17:00:37Z Fix manifest schema generation: `TomlOptLevel` and `StringOrVec` (#17660) — 3 files, no match
- #17669 [landed] 2026-11-02T13:35:35Z chore(deps): update actions/deploy-pages action to v5.0.1 (#17669) — 1 files, no match
- #17670 [landed] 2026-11-02T13:36:25Z chore(deps): update rust-lang/crates-io-auth-action action to v1.0.6 (#17670) — 1 files, no match
- #17679 [landed] 2026-11-02T22:36:27Z test: Update https certificate failed messages (#17679) — 1 files, no match
- #17676 [landed] 2026-11-03T00:17:39Z Allow `uncommon_codepoints` in confusable test (#17676) — 1 files, no match
- #17675 [landed] 2026-11-03T20:52:16Z Clean `/out` dir before compilation  (#17675) — 3 files, no match
- #17668 [landed] 2026-11-03T21:25:31Z Link to `cargo search` result's crates.io pages (#17668) — 1 files, no match
- #17665 [landed] 2026-11-04T02:56:21Z fix(registry): handle HTTP 410/451 for missing crates (#17665) — 2 files, no match
- #17682 [landed] 2026-11-04T12:26:45Z book faq.md: remove misplaced `)` in offline section (#17682) — 1 files, no match
- #17687 [landed] 2026-11-04T21:26:50Z fix: proc-macro typo in &String -> CrateType impl (#17687) — 1 files, no match
- #17598 [landed] 2026-11-05T00:23:28Z feat(cargo-platform): implement Serialize/Deserialize for Cfg & CfgExpr (#17598) — 6 files, no match
- #17678 [landed] 2026-11-05T18:21:59Z fix(profile): preserve inherited strip  (#17678) — 2 files, no match
- #17692 [landed] 2026-11-05T22:22:33Z chore: Update libssh2-sys to 0.3.4 (#17692) — 2 files, no match
- #17698 [landed] 2026-11-07T18:12:50Z fix(lockfile): sort unused patches in Cargo.lock (#17698) — 2 files, no match
- #17697 [landed] 2026-11-07T18:15:11Z fix(schema): Improve deserialization errors and performance (#17697) — 10 files, no match
- #17703 [landed] 2026-11-08T19:13:46Z Use trusted publishing for the home crate (#17703) — 1 files, no match
- #17699 [landed] 2026-11-09T04:41:02Z refactor(config): Pull deserialiation into the config layer (#17699) — 9 files, no match
- #17701 [landed] 2026-11-09T17:14:31Z perf(parse): Trade remote manifest diagnostic quality for performance (#17701) — 2 files, no match
- #17702 [landed] 2026-11-09T17:45:57Z fix(doc): do not suggest cargo fix for rustdoc warnings (#17702) — 2 files, no match
- #17706 [landed] 2026-11-10T01:28:09Z Reduce memory allocation in crate_type.rs (#17706) — 1 files, no match
- #17689 [landed] 2026-11-10T01:37:08Z fix: dont strip if any transtive dep has debuginfo on  (#17689) — 2 files, no match
- #17691 [landed] 2026-11-10T05:04:58Z fix: strip host deps whose debuginfo was weakened already (#17691) — 2 files, no match
- #17683 [landed] 2026-11-10T05:42:53Z feat(schema): Expose SBOM types (#17683) — 22 files, no match
- #17707 [landed] 2026-11-10T21:41:54Z test: Make cross compile test work with annotate-snippets whitespace changes (#17707) — 1 files, no match
- #17711 [landed] 2026-11-11T07:52:10Z Update documentation about adding new publishable crates (#17711) — 1 files, no match
- #17709 [landed] 2026-11-11T12:33:16Z chore: bump to 0.103.0; update changelog (#17709) — 3 files, no match
- #17708 [landed] 2026-11-11T17:29:19Z feat(config): Add a generated schema file (#17708) — 7 files, no match
- #17712 [landed] 2026-11-11T21:01:05Z chore: Update annotate-snippets to 0.12.18 (#17712) — 37 files, no match
- #17710 [landed] 2026-11-11T22:44:15Z feat: OSC 8 link for package name in cargo info (#17710) — 10 files, no match
- #17713 [landed] 2026-11-12T04:57:04Z refactor: Misc cleanup while playing with config (#17713) — 11 files, no match
- #17718 [landed] 2026-11-12T17:50:44Z Unified invoked.timestamp location for compilation and build script units (#17718) — 12 files, no match
- #17719 [landed] 2026-11-12T23:03:43Z chore: fix CI errors due to 1.100 (#17719) — 3 files, no match
- #17720 [landed] 2026-11-13T01:27:08Z chore(deps): update crate-ci/typos action to v1.52.1 (#17720) — 1 files, no match
- #17726 [landed] 2026-11-13T01:28:27Z chore(deps): update actions/upload-artifact action to v7 (#17726) — 1 files, no match
- #17721 [landed] 2026-11-13T01:56:22Z chore(deps): update msrv to v1.100 (#17721) — 12 files, no match
- #17714 [landed] 2026-11-13T02:47:16Z feat(config): Iterate on config.toml's schema (#17714) — 3 files, no match
- #17725 [landed] 2026-11-13T03:26:39Z chore(deps): update actions/checkout action to v7 (#17725) — 5 files, no match
- … 34 more candidates without file matches

### 48. `rust-lang/cargo#17806@2026-11-26T15:48:44Z`
- PR: https://github.com/rust-lang/cargo/pull/17806 · removed 2026-11-26T15:48:44Z by github-merge-queue · admitted 2026-11-26T15:39:58Z · group head `ecf1a3443e67` · base `a579be8c3796`
- PR files (12): `src/util/frontmatter.rs`, `src/workspace/editor/manifest.rs`, `tests/testsuite/cargo_add/mod.rs`, `tests/testsuite/cargo_add/script_bom_bare/in/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_bare/mod.rs`, `tests/testsuite/cargo_add/script_bom_bare/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_bare/stderr.term.svg`, `tests/testsuite/cargo_add/script_bom_frontmatter/in/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/mod.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/stderr.term.svg`, `tests/testsuite/script/cargo.rs`
- head at attempt `f2b24ca51593` (merge-group commit parent); t_ci 2026-11-25T18:02:48Z (fallback: PR creation); head at next event `-`; next event {'at': '2026-11-26T16:04:13Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-26T16:04:13Z head `f2b24ca515` → failed_checks; 2026-11-26T18:19:07Z head `4e1b8027bd` → merged
- final: MERGED head `4e1b8027bda4` merged 2026-11-26T18:54:15Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction True; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `foo/script.rs`, `script.rs`, `src/util/network/retry.rs`, `src/util/sqlite.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/script/cargo.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Linux x86_64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45851398336/job/140018398362
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:5144 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.59s

     Running tests/build-std/main.rs (target/debug/build/cargo/c03f948a65c19807/out/build_std-c03f948a65c19807)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test alt_registry::publish_with_transitive_dep ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::same_metadata_different_directory ... ok
test build::should_not_include_build_script_out_dir_path_in_rustc_args ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::config_target_dir_tag_valid ... ok
test clean::clean_spec_version ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::env_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...
test patch::new_minor ... ok
...
test patch::patch_older ... ok
test patch::patch_in_virtual ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git ... ok
test patch::patch_to_git_pull_request ... ok
...
test patch::unused_from_config ... ok
test path::base_without_path ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test patch::unused_git ... ok
test path::cargo_compile_with_root_dev_deps ... ok
...
test registry::disallow_network_git ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test rename_deps::rename_with_dash ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::release_short_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_same_name_documents_lib ... ok
test rustdoc::rustdoc_simple_html ... ok
```
- **CI / Tests Linux x86_64 stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45851398336/job/140018398503
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:140 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_missing_close ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.95s

     Running tests/build-std/main.rs (target/debug/build/cargo/ac22d4b7d3124e3b/out/build_std-ac22d4b7d3124e3b)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test clean::explicit_target_dir_tag_invalid_signature ... ok
test clean::explicit_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::one_install_should_be_bad ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
... [excerpt truncated] ...
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test rename_deps::rename_with_dash ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::quiet_arg ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::release_short_works ... ok
test run::print_available_targets_within_virtual_workspace ... ok
...
test rustdoc::rustdoc_args ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test rustup::typical_rustup ... ok
test sbom::artifact_dep ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
test sbom::simple ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
```
- **CI / Tests Linux aarch64 stable** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45851398336/job/140018398512
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:135 The operation was canceled.
```text
Get:17 http://ports.ubuntu.com/ubuntu-ports noble-security/universe Translation-en [249 kB]
Get:18 http://ports.ubuntu.com/ubuntu-ports noble-security/restricted arm64 Packages [2801 kB]
Get:19 http://ports.ubuntu.com/ubuntu-ports noble-security/restricted Translation-en [429 kB]
Fetched 15.8 MB in 3s (4536 kB/s)
Reading package lists...
...
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.86s

     Running tests/build-std/main.rs (target/debug/build/cargo/bb9f4aac918dd230/out/build_std-bb9f4aac918dd230)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 9 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_with_bin_artifact_and_lib_false ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_without_nightly_aborts_with_error ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::dep_of_artifact_dep_same_target_specified ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::rustc_wrapper_relative ... ok
...
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::quiet_does_not_show_summary ... ok
test clean_legacy_layout::cargo_clean_simple ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
... [excerpt truncated] ...
test registry::differ_only_by_metadata ... ok
test registry::fetch_downloads_git ... ok
test registry::fetch_downloads_http ... ok
...
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_dependency ... ok
test replace::different_version ... ok
test replace::invalid_semver_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
test run::run_bin_example ... ok
test run::run_example_autodiscover_2015 ... ok
...
test rustdoc::rustdoc_binary_args_passed ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ignored, --output-format is unstable
test rustdoc::rustdoc_json_stable ... ok
test rustdoc::rustdoc_json_without_unstable_options ... ok
...
test rustup::relative_toolchain_path_uses_proxy ... ok
test rustup::custom_calls_other_cargo ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::artifact_dep ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ignored, -Zscript is unstable
test script::rustc::fence_indented ... ignored, -Zscript is unstable
test script::rustc::fence_indented_mismatch ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_1 ... ignored, -Zscript is unstable
test script::rustc::fence_mismatch_2 ... ignored, -Zscript is unstable
test script::rustc::fence_too_many_dashes ... ignored, -Zscript is unstable
test script::rustc::fence_unclosed_1 ... ignored, -Zscript is unstable
...
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45851398336/job/140018398570
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:2363 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.32s

     Running tests\build-std\main.rs (target\debug\build\cargo/065a59424c328d13\out\build_std-065a59424c328d13.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/1ece0f680a0d5e89\out\testsuite-1ece0f680a0d5e89.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::index_version_filtering ... ok
test artifact_dep::non_build_script_deps_adopt_specified_target_unconditionally ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_custom_aliases_with_descriptions ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::clean_p_respects_build_target_config ... ok
test clean_legacy_layout::clean_remove_rlib_rmeta ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45851398336/job/140018398579
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:1459 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.19s

     Running tests\build-std\main.rs (target\debug\build\cargo/4325add87b7b7076\out\build_std-4325add87b7b7076.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/9219de6c0c19bfbd\out\testsuite-9219de6c0c19bfbd.exe)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test build_dir_legacy::template_workspace_path_hash ... ok
test build_dir_legacy::template_workspace_root ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45851398336/job/140018398678
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_aarch64_nightly_ubu" failed
  - annotation failure `.github`:1804 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.26s

     Running tests\build-std\main.rs (target\debug\build\cargo/ff675267020cf4c8\out\build_std-ff675267020cf4c8.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/3df14b5aad885622\out\testsuite-3df14b5aad885622.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_add::overwrite_public_with_no_public::case ... ok
test cargo_add::overwrite_public::case ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux x86_64 beta, Tests Windows aarch64 MSVC nightly, Tests Windows aarch64 MSVC stable, Tests macOS aarch64 nightly, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17818 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17819 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-26T16:04:13Z head ``; removed 2026-11-26T16:12:19Z failed_checks; added 2026-11-26T18:19:07Z head `4e1b8027bd`; merged 2026-11-26T18:54:15Z; removed 2026-11-26T18:54:15Z merged
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 10, 115 files
artefact matches in base files: `tests/build-std/main.rs`, `tests/testsuite/script/cargo.rs`
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17798 [landed] 2026-11-25T20:08:57Z fix(compile): Differentiate levels of debug info  (#17798) — **matches: `tests/build-std/main.rs`, `tests/testsuite/script/cargo.rs`**
- #17815 [landed] 2026-11-26T12:14:01Z Reduce the usage of `sleep_ms()` in testsuite (#17815) — 4 files, no match

### 49. `rust-lang/cargo#17806@2026-11-26T16:12:19Z`
- PR: https://github.com/rust-lang/cargo/pull/17806 · removed 2026-11-26T16:12:19Z by github-merge-queue · admitted 2026-11-26T16:04:13Z · group head `3e3643d84eab` · base `a579be8c3796`
- PR files (12): `src/util/frontmatter.rs`, `src/workspace/editor/manifest.rs`, `tests/testsuite/cargo_add/mod.rs`, `tests/testsuite/cargo_add/script_bom_bare/in/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_bare/mod.rs`, `tests/testsuite/cargo_add/script_bom_bare/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_bare/stderr.term.svg`, `tests/testsuite/cargo_add/script_bom_frontmatter/in/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/mod.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/stderr.term.svg`, `tests/testsuite/script/cargo.rs`
- head at attempt `f2b24ca51593` (merge-group commit parent); t_ci 2026-11-25T18:02:48Z (fallback: PR creation); head at next event `4e1b8027bda4`; next event {'at': '2026-11-26T18:19:07Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-26T18:19:07Z head `4e1b8027bd` → merged
- final: MERGED head `4e1b8027bda4` merged 2026-11-26T18:54:15Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged False; same-head reproduction False; head changed before next True; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `foo/script.rs`, `script.rs`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/script/cargo.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949207
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:2350 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.74s

     Running tests\build-std\main.rs (target\debug\build\cargo/ff675267020cf4c8\out\build_std-ff675267020cf4c8.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/3df14b5aad885622\out\testsuite-3df14b5aad885622.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::cargo_subcommand_args ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::clean_spec_reserved ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::env_target_dir_tag_symlink ... ok
...
test clean::explicit_target_dir_tag_symlink ... ok
test clean::explicit_target_dir_tag_valid ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949284
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:2195 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.04s

     Running tests\build-std\main.rs (target\debug\build\cargo/065a59424c328d13\out\build_std-065a59424c328d13.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/1ece0f680a0d5e89\out\testsuite-1ece0f680a0d5e89.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::index_version_filtering ... ok
test artifact_dep::non_build_script_deps_adopt_specified_target_unconditionally ... ok
...
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test cargo_tree::deps::proc_macro_features ... ok
test cargo_tree::deps::source_kinds ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949337
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:1611 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_shebang ... ok
test util::frontmatter::test::split_too_few_dashes ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.24s

     Running tests\build-std\main.rs (target\debug\build\cargo/e96c3ad275eb271d\out\build_std-e96c3ad275eb271d.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/5079aab14cf55fd3\out\testsuite-5079aab14cf55fd3.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test build_script_env::rerun_if_env_exists_in_config ... ok
test build_script_env::rerun_if_env_newly_added_in_config ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949354
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:1159 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.82s

     Running tests\build-std\main.rs (target\debug\build\cargo/01b4c1769075004b\out\build_std-01b4c1769075004b.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/cf90679240a9c523\out\testsuite-cf90679240a9c523.exe)
...
test alt_registry::registry_and_git_dep_works ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test bench::lib_with_standard_name ... ok
test bench::many_similar_names ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests Windows x86_64 gnu nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949398
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:637 The operation was canceled.
```text
   Compiling git2-curl v0.22.0
   Compiling cargo-test-support v0.12.2 (D:\a\cargo\cargo\crates\cargo-test-support)
##[error]The operation was canceled.
Post job cleanup.
[command]"C:\Program Files\Git\bin\git.exe" version
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949451
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Linux_x86_64_nightly_ubun" failed
  - annotation failure `.github`:2625 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.47s

     Running tests/build-std/main.rs (target/debug/build/cargo/f3f26792f315dcef/out/build_std-f3f26792f315dcef)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/74c9b806834f32ab/out/testsuite-74c9b806834f32ab)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::rustc_wrapper_relative ... ok
test build::same_metadata_different_directory ... ok
test build::should_include_deps_paths_of_lib_crate_type_with_proc_macro_true ... ok
test build::should_not_include_current_build_unit_path_in_rustc_args ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test dep_info::non_local_build_script ... ok
test diagnostics::dont_panic_on_render ... ok
##[error]The operation was canceled.
Post job cleanup.
[command]/opt/homebrew/bin/git version
```
- … 7 more failing jobs: Tests Linux aarch64 nightly, Tests Linux aarch64 stable, Tests Linux x86_64 beta, Tests Linux x86_64 nightly, Tests Linux x86_64 stable, Tests macOS aarch64 stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17818 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17819 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
- 2026-11-26T17:45:59Z commit `a177896dd0` parents=1 test(script): Show frontmatter is ignored after a UTF-8 BOM — files: `src/util/frontmatter.rs`, `tests/testsuite/cargo_add/mod.rs`, `tests/testsuite/cargo_add/script_bom_bare/in/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_bare/mod.rs`, `tests/testsuite/cargo_add/script_bom_bare/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_bare/stderr.term.svg`, `tests/testsuite/cargo_add/script_bom_frontmatter/in/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/mod.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/stderr.term.svg`, `tests/testsuite/script/cargo.rs`
- 2026-11-26T17:45:59Z commit `4e1b8027bd` parents=1 fix(script): Skip a UTF-8 BOM before parsing the frontmatter — files: `src/util/frontmatter.rs`, `src/workspace/editor/manifest.rs`, `tests/testsuite/cargo_add/script_bom_bare/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/stderr.term.svg`, `tests/testsuite/script/cargo.rs`
- 2026-11-26T17:47:41Z force_push `4e1b8027bd` parents=1 fix(script): Skip a UTF-8 BOM before parsing the frontmatter — files: `src/util/frontmatter.rs`, `src/workspace/editor/manifest.rs`, `tests/testsuite/cargo_add/script_bom_bare/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/out/cargo-test-fixture.rs`, `tests/testsuite/cargo_add/script_bom_frontmatter/stderr.term.svg`, `tests/testsuite/script/cargo.rs`
#### Later queue events
added 2026-11-26T18:19:07Z head `4e1b8027bd`; merged 2026-11-26T18:54:15Z; removed 2026-11-26T18:54:15Z merged
#### Comments (removal → next admission or +7 d)
- 2026-11-26T16:45:30Z **weihanglo** (MEMBER): You might need to rebase onto master to get snapshot up to date ⏎  ⏎ https://github.com/rust-lang/cargo/actions/runs/45855294910/job/140031949777#step:21:5370
- 2026-11-26T17:47:45Z **rustbot** (COLLABORATOR): This PR was rebased onto a different master commit. Here's a [range-diff](https://triage.rust-lang.org/gh-range-diff/rust-lang/cargo/df742db36461027c257890d835485e9b7e55d83b..f2b24ca51593602fe4c125f2fcbff2b887891cd0/a579be8c3796f0ac91e9b58a4bdeeef024a139ce..4e1b8027bda46da4797b1e9c285768b480858cd1) highlighting what actually changed. ⏎  ⏎ *Rebasing is a normal part of keeping PRs up to date, so no action is needed—this note is just to help reviewers.*
#### Base since merge base (compare head…group base): ahead_by 10, 115 files
artefact matches in base files: `tests/build-std/main.rs`, `tests/testsuite/script/cargo.rs`
#### Candidate partners (2: landed in (t_ci, group creation] + in flight ahead)
- #17798 [landed] 2026-11-25T20:08:57Z fix(compile): Differentiate levels of debug info  (#17798) — **matches: `tests/build-std/main.rs`, `tests/testsuite/script/cargo.rs`**
- #17815 [landed] 2026-11-26T12:14:01Z Reduce the usage of `sleep_ms()` in testsuite (#17815) — 4 files, no match

### 50. `rust-lang/cargo#17818@2026-11-26T23:15:35Z`
- PR: https://github.com/rust-lang/cargo/pull/17818 · removed 2026-11-26T23:15:35Z by github-merge-queue · admitted 2026-11-26T22:56:26Z · group head `185155af2202` · base `1c15deee3cd6`
- PR files (2): `src/sources/git/cli.rs`, `src/sources/git/utils.rs`
- head at attempt `e02de4adbd2b` (merge-group commit parent); t_ci 2026-11-26T22:06:58Z; head at next event `e02de4adbd2b`; next event {'at': '2026-11-26T23:32:10Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-26T23:32:10Z head `e02de4adbd` → merged
- final: MERGED head `e02de4adbd2b` merged 2026-11-27T00:06:02Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/global_cache_tracker.rs`, `benches/resolve.rs`, `crates/cargo-test-macro/src/lib.rs`, `crates/cargo-test-support/src/lib.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/bin/capture-last-use.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/patch.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Fetch smoke test'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45907919664/job/140209031601
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:42 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.58s

     Running tests/build-std/main.rs (target/debug/build/cargo/4c4171fd432c111d/out/build_std-4c4171fd432c111d)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/ceca99eaf212011f/out/testsuite-ceca99eaf212011f)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
...
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_empty_package_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::clean_spec_reserved ... ok
test clean::doc_with_package_selection ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::quiet_does_not_show_summary ... ok
test clean_legacy_layout::target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
... [excerpt truncated] ...

   Doc-tests cargo_test_macro
...
test crates/cargo-test-macro/src/lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_support
...
test crates/cargo-test-support/src/lib.rs - main_file (line 597) ... ok

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.81s; merged doctests compilation took 0.79s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.35s; merged doctests compilation took 0.34s
...
test crates/cargo-util-config/src/lib.rs - (line 12) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 1.14s; merged doctests compilation took 1.12s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.45s; merged doctests compilation took 0.44s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Fetch smoke test'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45907919664/job/140209031622
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:492 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.53s

     Running tests\build-std\main.rs (target\debug\build\cargo/065a59424c328d13\out\build_std-065a59424c328d13.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/1ece0f680a0d5e89\out\testsuite-1ece0f680a0d5e89.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::index_version_filtering ... ok
test artifact_dep::non_build_script_deps_adopt_specified_target_unconditionally ... ok
...
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::target_dir_is_file ... ok
test clean_legacy_layout::target_dir_is_symlink_dir ... ok
...
test concurrent::concurrent_installs ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...

   Doc-tests cargo_test_macro
...
test crates\cargo-test-macro\src\lib.rs - cargo_test (line 24) ... ignored

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_support
...
test crates\cargo-test-support\src\lib.rs - t (line 70) ... ok

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

all doctests ran in 1.00s; merged doctests compilation took 0.96s
...
test crates\cargo-util\src\process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.02s

all doctests ran in 0.51s; merged doctests compilation took 0.47s
...
test crates\cargo-util-config\src\lib.rs - (line 12) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 1.47s; merged doctests compilation took 1.45s
...
test crates\cargo-util-schemas\src\core\package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.45s; merged doctests compilation took 0.42s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
```
- **CI / Tests Windows x86_64 gnu nightly** [failure, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45907919664/job/140209031653
  - annotation failure `.github`:5386 Process completed with exit code 101.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.33s

     Running tests\build-std\main.rs (target\debug\build\cargo/4325add87b7b7076\out\build_std-4325add87b7b7076.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/9219de6c0c19bfbd\out\testsuite-9219de6c0c19bfbd.exe)
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::cross_doctests_works_with_artifacts ... ok
...
test artifact_dep::disallow_using_example_binaries_as_artifacts ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::index_version_filtering ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_commands_with_descriptions ... ok
test cargo_command::list_command_resolves_symlinks ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
...
test concurrent::debug_release_ok ... ok
test concurrent::concurrent_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
...
... [excerpt truncated] ...
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
test run::run_bin_example ... ok
test run::run_example_autodiscover_2015 ... ok
...
test rustdoc::rustdoc_same_name_documents_lib ... ok
test rustdoc::rustdoc_simple_html ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_target ... ok
test rustdoc::rustdoc_simple ... ok
...
test sbom::artifact_dep ... ok
test rustup::typical_rustup ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::simple ... ok
test sbom::enabling_sbom_invalidates_fingerprint ... ok
...
test script::rustc::fence_close_extra_after ... ok
test script::cargo::warning_without_edition ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_indented ... ok
test script::cargo::use_script_config ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_too_many_dashes ... ok
test script::rustc::fence_unclosed_1 ... ok
...
test ssh::known_host_works ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::no_known_host ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::same_key_different_hostname ... ignored, CARGO_CONTAINER_TESTS must be set
test ssh::ssh_key_in_config ... ignored, CARGO_CONTAINER_TESTS must be set
test standard_lib::basic ... ignored, does not work on windows-gnu
...
test standard_lib::check_std ... ignored, does not work on windows-gnu
test standard_lib::depend_same_as_std ... ignored, does not work on windows-gnu
```
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45907919664/job/140209031680
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:3656 The operation was canceled.
```text
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.65s

     Running tests\build-std\main.rs (target\debug\build\cargo/01b4c1769075004b\out\build_std-01b4c1769075004b.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/cf90679240a9c523\out\testsuite-cf90679240a9c523.exe)
...
test alt_registry::registries_index_relative_url ... ok
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::decouple_same_target_transitive_dep_from_artifact_dep ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_simple ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::same_metadata_different_directory ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_does_not_touch_non_workspace_packages ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::bin_private_items_deps ... ok
...
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_help_message ... ok
test doc::document_only_lib ... ok
...
test freshness_checksum::rebuild_sub_package_then_while_package ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
...
test git::dont_require_submodules_are_checked_out ... ok
test git::dirty_submodule ... ok
test git::different_user_relative_submodules ... ok
test git::doctest_same_name ... ok
test git::fetch_downloads ... ok
...
test global_cache_tracker::forward_compatible ... ok
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::compatible_with_older_cargo ... ok
test help::help_alias ... ok
...
test local_registry::interdependent ... ok
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::not_found ... ok
test local_registry::multiple_names ... ok
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45907919664/job/140209031693
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:37 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
     Running tests/build-std/main.rs (target/debug/build/cargo/f3f26792f315dcef/out/build_std-f3f26792f315dcef)

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.64s


...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/74c9b806834f32ab/out/testsuite-74c9b806834f32ab)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_only_specified_artifact_library ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
...
test clean_legacy_layout::config_target_dir_tag_symlink ... ok
test clean_legacy_layout::config_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::doc_with_package_selection ... ok
test clean_legacy_layout::env_target_dir_is_file ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::simple_install ... ok
... [excerpt truncated] ...
test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 1.07s; merged doctests compilation took 1.05s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.37s; merged doctests compilation took 0.35s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test crates/crates-io/lib.rs - Registry<T>::new_handle (line 216) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.29s; merged doctests compilation took 0.28s
...
test crates/home/src/lib.rs - cargo_home (line 70) ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.28s; merged doctests compilation took 0.27s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests rustfix
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

##[group]Run cargo test -p build-rs -F unstable
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/45907919664/job/140209031700
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:19 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.32s

     Running tests\build-std\main.rs (target\debug\build\cargo/ff675267020cf4c8\out\build_std-ff675267020cf4c8.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/3df14b5aad885622\out\testsuite-3df14b5aad885622.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_duplicate_build_targets ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::self_dependency ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_not_present ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::explicit_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::env_target_dir_tag_not_present ... ok
test clean_legacy_layout::env_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::package_cleans_all_the_things ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...

all doctests ran in 1.09s; merged doctests compilation took 1.02s
...
test crates\cargo-util\src\process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.47s; merged doctests compilation took 0.45s
...
test crates\cargo-util-config\src\lib.rs - (line 12) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 1.30s; merged doctests compilation took 1.28s
...
test crates\cargo-util-schemas\src\core\package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.44s; merged doctests compilation took 0.41s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests crates_io
...
test crates\crates-io\lib.rs - Registry<T>::new_handle (line 216) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.38s; merged doctests compilation took 0.36s
...
test crates\home\src\lib.rs - cargo_home (line 70) ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.30s; merged doctests compilation took 0.28s
...
```
- … 2 more failing jobs: Tests Windows aarch64 MSVC stable, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17806 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17806 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17819 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-26T23:32:10Z head `e02de4adbd`; removed 2026-11-27T00:06:01Z merged; merged 2026-11-27T00:06:02Z
#### Comments (removal → next admission or +7 d)
- 2026-11-26T23:32:04Z **weihanglo** (MEMBER): windows-gnub stack overflowed again ⏎  ⏎ https://github.com/rust-lang/rust/pull/166322 this should mitigate it ⏎  ⏎ requeuing
#### Base since merge base (compare head…group base): ahead_by 10, 16 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

### 51. `rust-lang/cargo#17819@2026-11-27T14:50:59Z`
- PR: https://github.com/rust-lang/cargo/pull/17819 · removed 2026-11-27T14:50:59Z by github-merge-queue · admitted 2026-11-27T14:32:07Z · group head `8220d8a8f3e3` · base `2a5e21d6df65`
- PR files (4): `tests/testsuite/build_script.rs`, `tests/testsuite/cache_messages.rs`, `tests/testsuite/doc.rs`, `tests/testsuite/workspaces.rs`
- head at attempt `1f99050c6f40` (merge-group commit parent); t_ci 2026-11-27T13:29:28Z; head at next event `1f99050c6f40`; next event {'at': '2026-11-27T15:03:26Z', 'type': 'AddedToMergeQueueEvent'}
- later attempts: 2026-11-27T15:03:26Z head `1f99050c6f` → merged
- final: MERGED head `1f99050c6f40` merged 2026-11-27T15:37:15Z
- facts: runs found True; bad run conclusions ['failure']; same head later merged True; same-head reproduction False; head changed before next False; re-admitted True; docs-only False; own CI vs failing jobs: pass
- error-named artefacts: `benches/resolve.rs`, `crates/cargo-test-support/src/registry.rs`, `crates/cargo-util-config/src/lib.rs`, `crates/cargo-util-schemas/src/core/package_id_spec.rs`, `crates/cargo-util/src/process_builder.rs`, `crates/crates-io/lib.rs`, `crates/home/src/lib.rs`, `src/util/network/retry.rs`, `tests/build-std/main.rs`, `tests/testsuite/main.rs`, `tests/testsuite/workspaces.rs`
- base delta to merge commit: 0 files
#### Failing jobs
- **CI / Tests Windows aarch64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/46016841395/job/140566024268
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:3639 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_lowercasing_github_urls ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::oxide::tests::shallow_lock_recovery_requires_existing_lock_and_matching_io_error ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.97s

     Running tests\build-std\main.rs (target\debug\build\cargo/01b4c1769075004b\out\build_std-01b4c1769075004b.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/cf90679240a9c523\out\testsuite-cf90679240a9c523.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test alt_registry::unknown_registry ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::calc_bin_artifact_fingerprint ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::doc_lib_true ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_duplicate_build_targets ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper_queries ... ok
test build::rustc_wrapper ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::clean_workspace_does_not_touch_non_workspace_packages ... ok
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::one_install_should_be_bad ... ok
test concurrent::same_project ... ok
...
test directory::version_missing ... ok
test directory::simple_install ... ok
test directory::workspace_different_locations ... ok
test doc::bin_private_items ... ok
test doc::crate_versions ... ok
...
test doc::doc_virtual_manifest_one_project ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::doc_workspace_open_binary_and_library ... ok
test doc::doc_workspace_open_help_message ... ok
...
test freshness_checksum::rebuild_sub_package_then_while_package ... ok
test freshness_checksum::rename_with_path_deps ... ok
test freshness_checksum::same_size_different_content ... ok
test freshness_checksum::rebuild_tests_if_lib_changes ... ok
test freshness_checksum::skip_checksum_check_in_selected_cargo_home_subdirs ... ok
...
test git::doctest_same_name ... ok
test git::dont_require_submodules_are_checked_out ... ok
test git::different_user_relative_submodules ... ok
test git::fetch_downloads ... ok
test git::fetch_downloads_with_gitoxide_then_git2 ... ok
...
test global_cache_tracker::tracks_sizes ... ok
test help::help_alias ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test help::help ... ok
test help::help_man_temp_file_extension ... ok
...
test local_registry::interdependent ... ok
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::not_found ... ok
test local_registry::multiple_names ... ok
```
- **CI / Tests macOS aarch64 nightly** [cancelled, attempt 1] failed steps ['Run cargo test --workspace --exclude cargo --exclude benchsuite --exclude resolver-tests'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/46016841395/job/140566024290
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:139 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::utils::tests::scp_to_ssh_produces_parseable_cache_urls ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.94s


...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/74c9b806834f32ab/out/testsuite-74c9b806834f32ab)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_incremental ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::clean_verbose ... ok
test clean::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::multiple_installs ... ok
test concurrent::one_install_should_be_bad ... ok
...
... [excerpt truncated] ...
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::dl_retry_single ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_twice ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_short_works ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_json_without_unstable_options ... ok
test rustc_info_cache::rustc_info_cache_with_wrappers ... ok
test rustdoc::rustdoc_json_same_crate_different_version ... ok
test rustdoc::rustdoc_only_bar_dependency ... ok
test rustdoc::rustdoc_simple_html ... ok
...
test rustup::relative_toolchain_path_uses_proxy ... ok
test rustup::typical_rustup ... ok
test sbom::crate_uses_different_features_for_build_and_normal_dependencies ... ok
test sbom::artifact_dep ... ok
test sbom::simple ... ok
...
test script::rustc::fence_close_extra_after ... ok
test script::rustc::fence_indented ... ok
test script::rustc::fence_mismatch_1 ... ok
test script::rustc::fence_mismatch_2 ... ok
test script::rustc::fence_indented_mismatch ... ok
test script::rustc::fence_unclosed_1 ... ok
test script::rustc::fence_too_many_dashes ... ok
...
```
- **CI / Tests Windows aarch64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/46016841395/job/140566024305
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:4031 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::oxide::tests::authentication_hints_preserve_causes_and_distinguish_network_errors ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.53s

     Running tests\build-std\main.rs (target\debug\build\cargo/e96c3ad275eb271d\out\build_std-e96c3ad275eb271d.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/5079aab14cf55fd3\out\testsuite-5079aab14cf55fd3.exe)
...
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_target_tuple ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::cross_doctests_works_with_artifacts ... ok
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::config_target_dir_tag_valid ... ok
test clean::clean_spec_version ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
...
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
test concurrent::git_same_repo_different_tags ... ok
... [excerpt truncated] ...
test doc::crate_versions ... ok
...
test doc::doc_test_include_file ... ok
test doc::doc_workspace_open_binary ... ok
test doc::doc_workspace_open_different_library_and_package_names ... ok
test doc::document_only_lib ... ok
test doc::doc_workspace_open_binary_and_library ... ok
...
test freshness_checksum::rebuild_tests_if_lib_changes ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::rename_with_path_deps ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::same_size_different_content ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::script_fails_stay_dirty ... ignored, requires -Zchecksum-hash-algorithm
test freshness_checksum::simulated_docker_deps_stay_cached ... ignored, requires -Zchecksum-hash-algorithm
...
test git::dirty_submodule ... ok
test git::doctest_same_name ... ok
test git::different_user_relative_submodules ... ok
test git::fetch_downloads ... ok
test git::git_cli_arg_injection_via_branch ... ok
...
test global_cache_tracker::read_only_locking_auto_gc ... ok
test global_cache_tracker::package_cache_lock_during_build ... ok
test global_cache_tracker::resilient_to_unexpected_files ... ok
test global_cache_tracker::tracks_sizes ... ok
test help::help_alias ... ok
...
test local_registry::crates_io_registry_url_is_optional ... ok
test local_registry::not_found ... ok
test local_registry::different_directory_replacing_the_registry_is_bad ... ok
test local_registry::multiple_names ... ok
test local_registry::multiple_versions ... ok
...
test lockfile_compat::totally_wild_checksums_works ... ok
test lockfile_compat::unlisted_checksum_is_bad_if_we_calculate ... ok
test lockfile_compat::same_name_version_different_sources ... ok
test lockfile_compat::v2_format_preserved ... ok
test lockfile_compat::v3_and_git ... ok
...
test lockfile_path::config_install_ignores_lock_file_path ... ok
```
- **CI / Tests Windows x86_64 MSVC nightly** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/46016841395/job/140566024315
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:5098 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.37s

     Running tests\build-std\main.rs (target\debug\build\cargo/ff675267020cf4c8\out\build_std-ff675267020cf4c8.exe)
...
test test_proc_macro ... ignored, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/3df14b5aad885622\out\testsuite-3df14b5aad885622.exe)
...
test alt_registry::warn_for_unused_fields ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dep::dependencies_of_dependencies_work_in_artifacts ... ok
test artifact_dep::doc_lib_true ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
...
test build::cargo_compile_with_bin_and_proc ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::rustc_wrapper_vv_probe_has_cargo_env ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_invalid_signature ... ok
test clean::env_target_dir_tag_not_present ... ok
test clean::different_dir ... ok
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
...
test clean_legacy_layout::explicit_target_dir_is_file ... ok
test clean_legacy_layout::env_target_dir_tag_valid ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_invalid_signature ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
...
test concurrent::multiple_installs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...
test patch::gitoxide_clones_shallow_old_git_patch ... ok
test patch::mismatched_version2 ... ok
test patch::mismatched_version_from_config_file_provided_via_cli ... ok
test patch::can_update_with_alt_reg ... ok
test patch::mismatched_version_with_prerelease ... ok
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_same_version ... ok
test patch::patch_older ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git_pull_request ... ok
test patch::patch_to_git ... ok
...
test path::base_without_path ... ok
test path::cargo_compile_with_root_dev_deps ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test patch::unused_git ... ok
test path::catch_tricky_cycle ... ok
...
test registry::disallow_network_http ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_dependency ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_works ... ok
test run::run_bins ... ok
test run::run_bin_different_name ... ok
```
- **CI / Tests Windows x86_64 MSVC stable** [cancelled, attempt 1] failed steps ['Run cargo test -p cargo'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/46016841395/job/140566024330
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:5270 The operation was canceled.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_dot_git ... ok
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_finds_nested_spurious_errors ... ok

test result: ok. 193 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 4.86s

     Running tests\build-std\main.rs (target\debug\build\cargo/065a59424c328d13\out\build_std-065a59424c328d13.exe)
...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests\testsuite\main.rs (target\debug\build\cargo/1ece0f680a0d5e89\out\testsuite-1ece0f680a0d5e89.exe)
...
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
test artifact_dep::allow_dep_renames_with_multiple_versions ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test aaa_trigger_cross_compile_disabled_check ... ok
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_deps_of_build_script ... ok
...
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::build_script_with_selected_dashed_bin_artifact_and_lib_true ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
...
test artifact_dir::artifact_dir_is_a_file ... ok
test artifact_dir::artifact_dir_rejected_on_stable ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::with_target_and_optional ... ok
test artifact_dep::transitive_build_script_artifact_dep_with_target ... ok
...
test build::cargo_compile_with_bin_and_crate_type ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_simple ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test cargo_command::list_command_looks_at_path ... ok
test cargo_command::list_command_handles_known_external_commands ... ok
test cargo_command::list_command_looks_at_path_case_mismatch ... ok
test cargo_command::list_command_resolves_symlinks ... ok
test cargo_command::list_commands_with_descriptions ... ok
...
test clean::env_target_dir_tag_symlink ... ok
test clean::env_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::explicit_target_dir_not_exists ... ok
test clean::explicit_target_dir_tag_not_present ... ok
...
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
test clean_legacy_layout::clean_workspace_with_extra_package_specifiers ... ok
...
test concurrent::concurrent_installs ... ok
test collisions::collision_doc_target ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
... [excerpt truncated] ...
test patch::multipatch ... ok
test patch::no_matches ... ok
...
test patch::patch_same_version ... ok
test patch::patch_older ... ok
test patch::patch_same_version_different_patch_locations ... ok
test patch::patch_to_git_pull_request ... ok
test patch::patch_to_git ... ok
...
test path::base_without_path ... ok
test path::cargo_compile_with_root_dev_deps ... ok
test patch::unused_with_mismatch_source_being_patched ... ok
test patch::unused_git ... ok
test path::catch_tricky_cycle ... ok
...
test registry::disallow_network_git ... ok
test registry::dl_retry_single ... ok
test registry::differ_only_by_metadata ... ok
test registry::differ_only_by_metadata_with_lockfile ... ok
test registry::fetch_downloads_http ... ok
test registry::fetch_downloads_git ... ok
...
test rename_deps::rename_dependency ... ok
test replace::invalid_semver_version ... ok
test replace::different_version ... ok
test replace::missing_version ... ok
test rename_deps::rename_with_dash ... ok
test rename_deps::rename_with_different_names ... ok
test replace::multiple_specs ... ok
test replace::no_override_self ... ok
...
test run::release_short_works ... ok
test run::release_works ... ok
test run::run_bin_different_name ... ok
test run::run_bins ... ok
test run::run_bin_example ... ok
...
test rustdoc::rustdoc_args ... ok
test rustdoc::rustdoc_invalid_output_format ... ok
```
- **CI / Tests macOS aarch64 stable** [cancelled, attempt 1] failed steps ['Check benchmarks'] · log HTTP 200 · https://github.com/rust-lang/cargo/actions/runs/46016841395/job/140566024356
  - annotation failure `.github`:1 The strategy configuration was canceled because "test.Windows_x86_64_gnu_nightl" failed
  - annotation failure `.github`:37 The operation was canceled.
  - annotation notice `.github`:1 Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.
```text
test sources::git::source::test::test_canonicalize_idents_by_stripping_trailing_url_slash ... ok
test sources::git::source::test::test_canonicalize_idents_does_not_strip_dot_git_for_sparse ... ok
test sources::git::source::test::test_canonicalize_idents_different_protocols ... ok
test sources::git::source::test::test_url_to_path_ident_without_path ... ok
test sources::git::source::test::test_url_to_path_ident_with_path ... ok
...
test util::frontmatter::test::split_invalid_escaped ... ok
test util::frontmatter::test::split_leading_newlines ... ok
test util::frontmatter::test::split_mismatched_dashes ... ok
test util::frontmatter::test::split_missing_close ... ok
test util::frontmatter::test::split_shebang ... ok
...
test util::network::retry::with_retry_repeats_the_call_then_works ... ok

test result: ok. 192 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 5.08s


...
test test_proc_macro ... ignored, requires nightly, CARGO_RUN_BUILD_STD_TESTS must be set

test result: ok. 0 passed; 0 failed; 8 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running tests/testsuite/main.rs (target/debug/build/cargo/ceca99eaf212011f/out/testsuite-ceca99eaf212011f)
...
test alt_registry::warn_for_unused_fields ... ok
test alt_registry::unknown_registry ... ok
test artifact_dep::allow_artifact_and_no_artifact_dep_to_same_package_within_different_dep_categories ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate ... ok
test artifact_dep::allow_artifact_and_non_artifact_dependency_to_same_crate_if_these_are_not_the_same_dep_kind ... ok
...
test artifact_dep::artifact_dep_target_specified ... ok
test artifact_dep::artifact_dep_target_does_not_propagate_to_proc_macro ... ok
test artifact_dep::build_script_deps_adopt_do_not_allow_multiple_targets_under_different_name_and_same_version ... ok
test artifact_dep::build_script_deps_adopt_specified_target_unconditionally ... ok
test artifact_dep::build_script_deps_adopts_target_platform_if_target_equals_target ... ok
...
test artifact_dep::build_script_with_bin_artifacts ... ok
test artifact_dep::check_target_equals_target_in_non_build_dependency_errors ... ok
test artifact_dep::check_transitive_artifact_dependency_with_different_target ... ok
test artifact_dep::check_with_invalid_artifact_dependency ... ok
test artifact_dep::check_missing_crate_type_in_package_fails ... ok
...
test artifact_dep::feature_resolution_works_for_cfg_target_specification ... ok
test artifact_dep::env_vars_and_build_products_for_various_build_targets ... ok
test artifact_dep::features_are_not_unified_among_lib_and_bin_dep_of_different_target ... ok
test artifact_dep::features_are_unified_among_lib_and_bin_dep_of_same_target ... ok
test artifact_dep::lib_with_bin_artifact_and_lib_false ... ok
...
test build::cargo_compile_incremental ... ok
test build::cargo_compile_with_empty_package_name ... ok
test build::cargo_compile_with_dep_name_mismatch ... ok
test build::cargo_compile_with_forbidden_bin_target_name ... ok
test build::cargo_compile_with_invalid_bin_target_name ... ok
...
test build::rustc_wrapper ... ok
test build::rustc_wrapper_queries ... ok
test build::same_metadata_different_directory ... ok
test build::self_dependency ... ok
test build::set_both_dylib_and_cdylib_crate_types ... ok
...
test clean::config_target_dir_tag_symlink ... ok
test clean::config_target_dir_tag_valid ... ok
test clean::different_dir ... ok
test clean::doc_with_package_selection ... ok
test clean::env_target_dir_tag_invalid_signature ... ok
...
test clean_legacy_layout::explicit_target_dir_not_exists ... ok
test clean_legacy_layout::explicit_target_dir_tag_not_present ... ok
test clean_legacy_layout::different_dir ... ok
test clean_legacy_layout::explicit_target_dir_tag_symlink ... ok
test clean_legacy_layout::explicit_target_dir_tag_valid ... ok
...
test compile_time_deps::proc_macro_dep ... ok
test concurrent::debug_release_ok ... ok
test concurrent::git_same_repo_different_tags ... ok
test concurrent::git_same_branch_different_revs ... ok
test concurrent::killing_cargo_releases_the_lock ... ok
test concurrent::multiple_installs ... ok
...
test directory::version_missing ... ok
... [excerpt truncated] ...

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests cargo_test_macro
...
   Doc-tests cargo_test_support

test result: ok. 0 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.00s


...
test crates/cargo-test-support/src/registry.rs - registry (line 5) - compile ... ok

test result: ok. 20 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.59s; merged doctests compilation took 0.58s
...
test crates/cargo-util/src/process_builder.rs - process_builder::ProcessBuilder::wrapped (line 600) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.26s; merged doctests compilation took 0.25s
...
test crates/cargo-util-config/src/lib.rs - (line 12) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s

all doctests ran in 0.76s; merged doctests compilation took 0.74s
...
test crates/cargo-util-schemas/src/core/package_id_spec.rs - core::package_id_spec::PackageIdSpec::parse (line 63) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

all doctests ran in 0.24s; merged doctests compilation took 0.24s
...
running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

```
- … 2 more failing jobs: Tests Windows x86_64 gnu nightly, conclusion
#### Own CI on the attempted head (check runs)
Clippy Linux x86_64=success, Clippy Windows x86_64 MSVC=success, Clippy macOS aarch64=success, Run zizmor=success, Spell Check with Typos=success, Tests Linux aarch64 nightly=success, Tests Linux aarch64 stable=success, Tests Linux x86_64 beta=success, Tests Linux x86_64 nightly=success, Tests Linux x86_64 stable=success, Tests Windows aarch64 MSVC nightly=success, Tests Windows aarch64 MSVC stable=success, Tests Windows x86_64 MSVC nightly=success, Tests Windows x86_64 MSVC stable=success, Tests Windows x86_64 gnu nightly=success, Tests macOS aarch64 nightly=success, Tests macOS aarch64 stable=success, Timing HTML report=success, build_std=success, check-version-bump=success, conclusion=success, docs=success, lint-docs=success, lockfile=success, msrv=success, resolver=success, rustfmt=success, schema=success, stale-label=success, wasm=success
#### Concurrent same-signature failures (±24 h, other PRs)
#17806 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17806 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo, #17818 (unrelated files): CI | Tests Windows aarch64 MSVC nightly | Run cargo test -p cargo
#### Follow-up commits (removal → next admission/merge)
none
#### Later queue events
added 2026-11-27T15:03:26Z head `1f99050c6f`; removed 2026-11-27T15:37:14Z merged; merged 2026-11-27T15:37:15Z
#### Comments (removal → next admission or +7 d)
none
#### Base since merge base (compare head…group base): ahead_by 3, 2 files
artefact matches in base files: none
#### Candidate partners (0: landed in (t_ci, group creation] + in flight ahead)

