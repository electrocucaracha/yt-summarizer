<!-- Markdownlint-disable MD024 -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [9.3.1] - 2026-12-15

### Changed

- The link-check suppression in the Makefile guidance documentation now sits inline at the end of the line it applies to instead of as a standalone comment above it. [db150c00](https://github.com/electrocucaracha/yt-summarizer/commit/db150c00d8689a09a4806627868c7a4d0ac5521d)

## [9.3.0] - 2026-12-15

### Added

- Metrics refreshes now fetch only view counts through a dedicated single-attempt HTTP path that neither retries, follows redirects, nor falls back to full watch-page scraping, cutting proxy traffic sharply. [1a16d05b](https://github.com/electrocucaracha/yt-summarizer/commit/1a16d05b1419ddaf3014934cc89c884048c6773e)

## [9.2.0] - 2026-12-08

### Added

- Release notes for versions 8.9.0 through 9.1.0 were moved out of the unreleased section into their own dated headings, each linked to the commit that introduced it, so [8ae84219](https://github.com/electrocucaracha/yt-summarizer/commit/8ae84219d5043e624154e3bceb1beeaa91849e09)

## [9.1.0] - 2026-12-08

### Added

- A funding configuration was added so the project surfaces GitHub's Sponsor button and directs supporters to its funding pages. [c8397c55](https://github.com/electrocucaracha/yt-summarizer/commit/c8397c55d5d06303c0c394562023fbfe7ff6c4a6)

## [9.0.0] - 2026-12-08

### Removed

- Generated OKF bundles now emit YAML frontmatter only for video concept notes, since the documentation site builder rejects frontmatter on other pages and previously failed bundle builds. [ae107b82](https://github.com/electrocucaracha/yt-summarizer/commit/ae107b8280905499e13319e26cf7c372b0dd73b0)

## [8.9.2] - 2026-12-07

### Changed

- Video metrics refresh now reads view and like counts from a small YouTube response instead of scraping the watch page, cutting per-video traffic to roughly 70 KB, and channel subscriber counts are no longer stored in frontmatter, so existing documents will stop carrying that value. [9e3ae4d0](https://github.com/electrocucaracha/yt-summarizer/commit/9e3ae4d0d78516f2419e767b9eebb0d4401119c9)

## [8.9.1] - 2026-12-04

### Changed

- Routine maintenance refreshes CI and pre-commit tooling to newer releases, keeping automation reliable and compatible with current platform behavior. [d7ebb555](https://github.com/electrocucaracha/yt-summarizer/commit/d7ebb555add85ac4c4b2b596554cd1b14baa0364)

## [8.9.0] - 2026-12-04

### Added

- Documentation tooling suppressions were added so lint and link-check automation no longer flags intentional patterns in the changelog and Makefile guidance, reducing false positives for maintainers. [5e4fa6ed](https://github.com/electrocucaracha/yt-summarizer/commit/5e4fa6ed16f0d93f82dfea15e2454e670f6efee5)

## [8.8.0] - 2026-11-23

### Added

- Normalized release notes for versions 8.6.0 to 8.7.3, enabling clear version history for users and maintainers with detailed information on new features, optimizations, and fixes for YAML frontmatter stability and YouTube stat count accuracy. [aecbab94](https://github.com/electrocucaracha/yt-summarizer/commit/aecbab941c9ed3453f96502c9c40e11b93258047)

## [8.7.3] - 2026-11-23

### Changed

- Optimized the service to fetch YouTube video metrics in parallel, resulting in significantly faster metrics collection for large collections without altering the output or affecting other data sources. [a2c16417](https://github.com/electrocucaracha/yt-summarizer/commit/a2c16417668b72ec50ce40ea01390d96f5735607)

## [8.7.2] - 2026-11-23

### Fixed

- Stabilized YAML frontmatter mappings by always quoting string values to prevent accidental type conversion and ensure consistent behavior. [b63cd9cd](https://github.com/electrocucaracha/yt-summarizer/commit/b63cd9cd73f1431025d577077d7609886dd8141c)

## [8.7.1] - 2026-11-22

### Changed

- Clarified the get_video_notes method's intent by explicitly defining the notes variable's type and adhering to code style consistency without altering functionality. [445cd935](https://github.com/electrocucaracha/yt-summarizer/commit/445cd9352a5b30a14053423753b878e9a8ff8d8c)

## [8.7.0] - 2026-11-22

### Added

- Optimized the CLI workflow by enabling automatic refresh of YouTube metrics for OKF video notes without affecting existing content or requiring Notion/LLM access. [5821adb0](https://github.com/electrocucaracha/yt-summarizer/commit/5821adb0f754174103cadb6130508ded9950236f)

## [8.6.1] - 2026-11-19

### Fixed

- Normalized YouTube stat counts now correctly exclude boolean values, ensuring accurate data storage by retaining only true integer counts, including zero and other non-negative integers. [d35f97ce](https://github.com/electrocucaracha/yt-summarizer/commit/d35f97ce3f053ffdbb4ed4619dd0ad47e9765090)

## [8.6.0] - 2026-11-19

### Added

- Normalized release notes for versions 8.2.2 through 8.5.0 have been introduced, providing clear version history and context for users and maintainers. [b37644ad](https://github.com/electrocucaracha/yt-summarizer/commit/b37644ad2b3ffffd94019043aa2ab665250d53f0)

## [8.5.0] - 2026-11-19

### Added

- Normalized YouTube public counts are now persisted and refreshed in OKF notes, enabling timely updates without requiring content changes. [373cbfc0](https://github.com/electrocucaracha/yt-summarizer/commit/373cbfc066a8586214610743c2ace8c20b8a7bae)

## [8.4.0] - 2026-11-13

### Added

- Introduced CODEOWNERS to automatically request review from @electrocucaracha for all changes, improving accountability and streamlining the review process. [4d427df1](https://github.com/electrocucaracha/yt-summarizer/commit/4d427df17ae6a5954b39a8a41dfbbb35bfb735e3)

## [8.3.2] - 2026-11-13

### Changed

- Updated several project dependencies to their latest versions. [fb4fa1cc](https://github.com/electrocucaracha/yt-summarizer/commit/fb4fa1ccf5f70bbb6db6816654c62d31a98dc754)

## [8.3.1] - 2026-11-12

### Changed

- Enabled consistent code style enforcement across the project by updating the linter workflow and tox environment to use pyproject.toml as the isort configuration file. [658278cc](https://github.com/electrocucaracha/yt-summarizer/commit/658278ccec843b740c0eda34a4f492d043130c44)

## [8.3.0] - 2026-11-11

### Added

- Enabled standardized import sorting across the codebase by introducing a configuration for isort in pyproject.toml that adheres to the black profile, ensuring consistent import order and style without introducing any breaking behavior or requiring migration. [561994d3](https://github.com/electrocucaracha/yt-summarizer/commit/561994d3fba4016a5b774e0b0660028d3cd66e80)

## [8.2.7] - 2026-11-11

### Changed

- Enabled improved import sorting and formatting capabilities by replacing isort with ruff, reducing tooling redundancy and consolidating formatting under a single tool. [19eb5222](https://github.com/electrocucaracha/yt-summarizer/commit/19eb52221d993a87f2721e388592c563b7e3ad24)

## [8.2.6] - 2026-11-10

### Changed

- Enabled detection of duplicated code in the CI workflow, helping to identify and reduce code duplication and improve code quality. [3a9c07e8](https://github.com/electrocucaracha/yt-summarizer/commit/3a9c07e8a32831698a4325937b3937f961aaaae2)

## [8.2.5] - 2026-11-10

### Fixed

- Normalized main points are now consistently formatted, capitalized, and free of extraneous punctuation, numbering, and code fences, and playlist table generation now escapes markdown-specific characters in video titles to avoid broken links. [1202bb58](https://github.com/electrocucaracha/yt-summarizer/commit/1202bb5814cb45f423f0b072c9a35c07d04aeefb)

## [8.2.4] - 2026-11-07

### Changed

- Updated GitHub Actions and hook versions across CI workflows and pre-commit configuration to their latest releases, improving compatibility, resolving bugs, and ensuring continued support for workflow execution. [e04bd4a8](https://github.com/electrocucaracha/yt-summarizer/commit/e04bd4a82112378870d157bdd73a784ea4daac59)

## [8.2.3] - 2026-11-07

### Changed

- Simplified the maintenance of linter configuration and CI steps by delegating to an upstream, versioned workflow, preserving custom rules and exclusions without altering linting behavior. [4b2628a0](https://github.com/electrocucaracha/yt-summarizer/commit/4b2628a0313fd06582a7d52c1e2591b0e8d8b75d)

## [8.2.2] - 2026-11-07

### Changed

- Enabled zero-tolerance duplicate code checking in both CI and local development workflows, ensuring consistent enforcement of code duplication policy and preventing duplication regressions. [73286bac](https://github.com/electrocucaracha/yt-summarizer/commit/73286bac1115f118c33c65db9a9cf4e32e6870fd)

## [8.2.1] - 2026-11-07

### Changed

- Simplified exception handling in the `get_context_window` function to improve clarity and maintainability without affecting its behavior or requiring any migration steps. [2da29e17](https://github.com/electrocucaracha/yt-summarizer/commit/2da29e17b2499453400fe23a9dfad46cefc73660)

## [8.2.0] - 2026-11-07

### Added

- Enabled customizable summaries for multilingual users by introducing a --language option and configurable context/window limits for Ollama models, ensuring reliable and accurate output across diverse LLM backends and contexts. [ffc87812](https://github.com/electrocucaracha/yt-summarizer/commit/ffc878124ff5d7367038f8ac8027d5682909c631)

## [8.1.0] - 2026-11-06

### Added

- Enabled detailed logging throughout the video processing and LLM request workflow to aid debugging and operational visibility, and optimized context window detection for Ollama-backed models to improve observability and reliability while maintaining compatibility with existing providers. [9d8f1197](https://github.com/electrocucaracha/yt-summarizer/commit/9d8f119759a45c940d3c9efd9900c241907fc9e2)

## [8.0.0] - 2026-11-06

### Removed

- Simplified the transcript fetching logging to prevent unnecessary exposure of exception information. [95f314c0](https://github.com/electrocucaracha/yt-summarizer/commit/95f314c0ee7fd8c85418b79f2dc91e995345fcd4)

## [7.6.1] - 2026-11-06

### Changed

- Optimized the docs workflow to run contributing.test and contributing.fmt tasks sequentially, improving the reliability and consistency of documentation-related checks by preventing potential race conditions and output mixing issues. [0af8b375](https://github.com/electrocucaracha/yt-summarizer/commit/0af8b37527b1b528b80f2d1a9567e986cfecfa7b)

## [7.6.0] - 2026-11-06

### Added

- Optimized transcript fetching diagnostics with structured debug logs and improved worker pool progress reporting. [b128b52d](https://github.com/electrocucaracha/yt-summarizer/commit/b128b52d07abc308052c22aa3df3da38dc697a54)

## [7.5.0] - 2026-11-06

### Added

- Enabled per-worker and overall video processing progress bars to display completed counts, percentage, and remaining videos, updating after each video completes, improving the user experience with a clearer view of processing progress. [d157f2c8](https://github.com/electrocucaracha/yt-summarizer/commit/d157f2c84aa194a4be92de890f7bec622e59d1b0)

## [7.4.0] - 2026-11-06

### Added

- Optimized video analysis performance by enabling concurrent processing with a configurable --workers option. [122c9efe](https://github.com/electrocucaracha/yt-summarizer/commit/122c9efe3ae9fadaf76534c0b654ee8183ef853a)

## [7.3.0] - 2026-11-06

### Added

- Detailed documentation for recent updates has been added to the project history, enabling users to track features and fixes across versions from 7.2.1 to 6.3.0. [b38e9480](https://github.com/electrocucaracha/yt-summarizer/commit/b38e94806c47d7e366407a0d6ce2581e5e24323b)

## [7.2.1] - 2026-11-06

### Changed

- Optimized the formatting of a multiline Python command in a subprocess call for improved readability and consistency with style guidelines without altering the test's logical behavior. [27c5028e](https://github.com/electrocucaracha/yt-summarizer/commit/27c5028ee83cbb8b0bc7ec3ed4574882969b282e)

## [7.2.0] - 2026-11-06

### Added

- Enabled configuration in environments where CLI arguments are inconvenient, such as containerized or automated deployments, by allowing log-level and playlist-url flags to be set via environment variables. [7ca8c0a7](https://github.com/electrocucaracha/yt-summarizer/commit/7ca8c0a768e3da46fbfd8ac1bedc0272c930acf5)

## [7.1.0] - 2026-11-06

### Added

- Enabled support for loading default configuration from .env files in the current working directory, with shell environment variables and explicit CLI options taking precedence in that order. [70604911](https://github.com/electrocucaracha/yt-summarizer/commit/70604911ce7b7c94f105983411005b8c5b3c837a)

## [7.0.2] - 2026-11-06

### Changed

- Tests now consistently use the standard UTC object from Python 3.11+ instead of timezone.utc, aligning with datetime best practices and eliminating redundant import statements. [ad13b5dd](https://github.com/electrocucaracha/yt-summarizer/commit/ad13b5dd46fb25e3498c065546b19050bc98c16b)

## [7.0.1] - 2026-11-06

### Fixed

- Clarified handling of NOTION_DATABASE_ID and OUTPUT_DIR environment variables to prevent configuration conflicts and make storage backend selection explicit. [048d464d](https://github.com/electrocucaracha/yt-summarizer/commit/048d464d9e6e76df4fa87f4651cc48f812d8483d)

## [7.0.0] - 2026-10-30

### Removed

- Simplified the Dockerfile by removing a redundant comment about build-base components, improving clarity without introducing breaking behavior or requiring migration steps. [993f2750](https://github.com/electrocucaracha/yt-summarizer/commit/993f27506a38bc05e56454d1fcf5bd0a74fc0833)

## [6.3.1] - 2026-10-30

### Changed

- Simplified package management and improved consistency by replacing explicit installation of gcc and musl-dev with the build-base package. [e9756da2](https://github.com/electrocucaracha/yt-summarizer/commit/e9756da28466e37950c6b396cfc43e7f1398fe92)

## [6.3.0] - 2026-10-30

### Added

- Enabled consistent package versions across builds through normalized base image and dependencies, and improved code quality and reliability through enhanced linter and formatter integration, while also introducing token-aware summarization to dynamically fit prompt inputs within model context limits, and updating GitHub Actions to their latest versions for simplified maintenance. [7beed6d1](https://github.com/electrocucaracha/yt-summarizer/commit/7beed6d123df28ff8066dd739a5c824acbbc51f1)

## [6.2.2] - 2026-10-30

### Changed

- Normalized the base image and dependencies to ensure consistent package versions across builds and improved reproducibility. [10393dc2](https://github.com/electrocucaracha/yt-summarizer/commit/10393dc212f073351b7b877d86b05a49d0079f95)

## [6.2.1] - 2026-10-30

### Changed

- Enabled consistent code quality and reliability across CI and developer tooling by enforcing standards and workflow safety through improved linter and formatter integration, workflow validation, and streamlined dependency installation. [387a9f97](https://github.com/electrocucaracha/yt-summarizer/commit/387a9f97579540dadd40ec3a25b56e17b1a86d76)

## [6.2.0] - 2026-10-27

### Added

- Enabled token-aware summarization, dynamically fitting prompt inputs within model context limits, while introducing explicit context window error handling and optional prompt compression. [d6df7a41](https://github.com/electrocucaracha/yt-summarizer/commit/d6df7a411c1c9f2ea58c27b07da8803711e38f62)

## [6.1.7] - 2026-10-13

### Changed

- Simplified the maintenance of GitHub Actions by updating to their latest versions and delegating version updates to the 'gh-updater' tool, reducing custom maintenance and ensuring compatibility with updated workflows. [41cffbbf](https://github.com/electrocucaracha/yt-summarizer/commit/41cffbbf20dd56d457e20fc6c1de52c2fe57f2fa)

## [6.1.6] - 2026-09-18

### Changed

- Simplified the version update job by reusing a shared workflow for maintainability and consistency, and updated the renovatebot/GitHub Action to v46.3.1 to include the latest upstream fixes and security updates. [c3347092](https://github.com/electrocucaracha/yt-summarizer/commit/c3347092019cf7150e9e9fc90c8a6c595b5183bc)

## [6.1.5] - 2026-09-18

### Changed

- Upgraded the ai-prepare-commit-msg pre-commit hook to v17.0.1 to ensure access to the latest features and fixes, with no breaking behavior or migration requirements. [e7191ef8](https://github.com/electrocucaracha/yt-summarizer/commit/e7191ef855317460c31b7413292c0d5dc875ee24)

## [6.1.4] - 2026-09-13

### Changed

- Shortened long lines and added empty lines for readability, adhering to style guidelines without introducing any breaking changes. [59262220](https://github.com/electrocucaracha/yt-summarizer/commit/59262220d2d760a0f4ab0131ec271c221af7e2dc)

## [6.1.3] - 2026-09-13

### Changed

- Simplified test fixture creation and clarified field handling in the OKF client, enabling easier extension and testing of the codebase. [a988d4a7](https://github.com/electrocucaracha/yt-summarizer/commit/a988d4a7fe7e60fd6bb85a32f965f099ad1422b4)

## [6.1.2] - 2026-09-13

### Fixed

- Videos already summarized on the filesystem are now skipped during playlist processing and CLI execution, preventing unnecessary API calls and improving efficiency. [879f7f9c](https://github.com/electrocucaracha/yt-summarizer/commit/879f7f9c9e2a082e2a7a4aed5fd43df0a437c586)

## [6.1.1] - 2026-09-13

### Fixed

- Resolved video enrichment to prevent unintended side effects by only returning enriched copies and ensuring original input integrity, while also correctly writing summarized videos missing from the filesystem. [da1a703a](https://github.com/electrocucaracha/yt-summarizer/commit/da1a703ab39080f2e59bf1a738c58c3f953771bf)

## [6.1.0] - 2026-09-13

### Added

- Enabled richer downstream integration and higher-quality documentation for knowledge bundles by introducing executive report generation for playlists with summaries and complete frontmatter in playlist, video, and index Markdown. [dded734f](https://github.com/electrocucaracha/yt-summarizer/commit/dded734ffa8c53d70867155c26bf79d22dd798bd)

## [6.0.0] - 2026-09-13

### Removed

- Simplified the documentation index and guides list to accurately reflect available content by removing unavailable sections for tutorials and reference and updating the how-to guides list to exclude missing content. [959ddf0a](https://github.com/electrocucaracha/yt-summarizer/commit/959ddf0ac524540a47c42e238f171b880649e7be)

## [5.3.0] - 2026-09-12

### Added

- Enabled comprehensive project history and improved release transparency for maintainers by adding detailed changelog entries for releases 3.1.0 through 5.1.0. [e9a5d317](https://github.com/electrocucaracha/yt-summarizer/commit/e9a5d317384c88fc4ad657c35f866588de3533f4)

## [5.2.0] - 2026-09-12

### Added

- Inserted a empty line before the "North America 2025" event header in the Cloud Native & Kubernetes AI Day section for improved readability and consistent Markdown formatting. [b9fce1f3](https://github.com/electrocucaracha/yt-summarizer/commit/b9fce1f39d4a501f7a3848023b706c7cedec43a4)

## [5.1.1] - 2026-09-12

### Changed

- Simplified code formatting to improve readability by breaking up long list comprehensions, string literals, and conditional expressions into multiple lines, resulting in no observable change to functionality. [83f91c5c](https://github.com/electrocucaracha/yt-summarizer/commit/83f91c5ce74964379ed26f4b54e509df3810a99d)

## [5.0.1] - 2026-09-12

### Changed

- Simplified the YouTube video processing to update the video object in place, eliminating unnecessary object duplication and streamlining the logic for callers who already own the video record. [75f24096](https://github.com/electrocucaracha/yt-summarizer/commit/75f24096e5e76db31d41ad4d9432bd2a3a9c03bf)

## [5.0.0] - 2026-09-12

### Removed

- Simplified maintenance for unnecessary interpreter versions by removing Python 3.10 from the tox environment list, allowing test environments to focus on Python 3.11 and 3.12. [94e873b1](https://github.com/electrocucaracha/yt-summarizer/commit/94e873b17f9f6b20ba098372e269a214e6050dd8)

## [4.0.0] - 2026-09-12

### Removed

- Streamlined documentation by eliminating redundant Copilot integration guidelines and ensuring the pull request template links correctly to the main contribution guidelines. [5ee70dd5](https://github.com/electrocucaracha/yt-summarizer/commit/5ee70dd52eaf4a7ae46152063806895943792e47)

## [3.1.1] - 2026-09-12

### Changed

- Enhanced the documentation layout to provide clear and authoritative guidance for users, including a visual pipeline diagram and expanded "Running the Application" guide covering various deployment scenarios and troubleshooting steps. [fc97869b](https://github.com/electrocucaracha/yt-summarizer/commit/fc97869b5a39d79dae195b65b9084dfe0abcd8af)

## [3.1.0] - 2026-09-12

### Added

- Detailed changelog entries have been introduced for releases 3.0.0 through 3.0.14, providing a complete project history and improved release documentation for future maintainers. [b88dfa30](https://github.com/electrocucaracha/yt-summarizer/commit/b88dfa3067a25746b5e1e5a2fa44cecd6ba673b4)

## [3.0.14] - 2026-09-12

### Changed

- Upgraded various Python packages, pre-commit hooks, and GitHub Actions used in CI workflows to their latest compatible versions, thereby improving security, compatibility, and performance of development and CI environments with no breaking changes introduced to runtime code. [1c201d13](https://github.com/electrocucaracha/yt-summarizer/commit/1c201d137f0d2d8b6afeb358cb3298ea8e9c37bf)

## [3.0.13] - 2026-09-12

### Changed

- Simplified datetime parsing for various Notion fields, allowing direct use of fromisoformat without unnecessary "Z" to "+00:00" replacement. [c8f25fa4](https://github.com/electrocucaracha/yt-summarizer/commit/c8f25fa467b26fc083d2b5e6ca8fc010469bbb7b)

## [3.0.12] - 2026-09-02

### Changed

- Updated the project's dependencies to use the latest compatible versions, ensuring the project benefits from up-to-date bugfixes and improvements. [c92f60e0](https://github.com/electrocucaracha/yt-summarizer/commit/c92f60e04386e6c61b3beb857c81cedd69d68224)

## [3.0.11] - 2026-09-02

### Changed

- Simplified the click.progressbar context manager for improved readability by using parentheses to group its components, resulting in a minor improvement in code clarity without affecting functionality or introducing breaking behavior. [2859d9bf](https://github.com/electrocucaracha/yt-summarizer/commit/2859d9bf94583070b05a10f0eac565dd74520f5c)

## [3.0.10] - 2026-09-02

### Fixed

- Simplified the extraction of GitHub tag names in the update_versions.sh script to remove the risk of mangling tag names and improve readability without affecting the script's functional behavior. [e94b1876](https://github.com/electrocucaracha/yt-summarizer/commit/e94b1876bf40b2ef4814efc9d545939ac5ba79aa)

## [3.0.9] - 2026-09-02

### Changed

- Simplified workflow version comments to include the leading "v" prefix, improving clarity and consistency in CI workflows by reducing ambiguity between SHA-pinned refs and semantic version tags. [8be5c68a](https://github.com/electrocucaracha/yt-summarizer/commit/8be5c68a1aca55ead633d171ea84f281299af360)

## [3.0.8] - 2026-09-02

### Changed

- Upgraded the ai-prepare-commit-msg hook to v14.0.0 to obtain the latest features and improvements, ensuring the codebase benefits from upstream fixes and enhancements in commit message preparation. [c5c280db](https://github.com/electrocucaracha/yt-summarizer/commit/c5c280dbd0dfa47165312d39587112bd9b5dcfb5)

## [3.0.7] - 2026-09-02

### Changed

- Optimized image builds by pinning gcc to 15.2.0-r5 and musl-dev to 1.2.6-r2, reducing build-time variability and potential breakages from future package releases. [3882a0ca](https://github.com/electrocucaracha/yt-summarizer/commit/3882a0ca1a03e2d2e9bc85a45cae4c0018a2c4a9)

## [3.0.6] - 2026-08-28

### Changed

- Updated the setup-node action to version 7.0.0 to ensure compatibility with the latest Node.js features and security patches, and standardized the renovatebot action version comment for consistency in workflow documentation. [113b3476](https://github.com/electrocucaracha/yt-summarizer/commit/113b34762ff055107e35c7d7cdc0f5dcce4c6a68)

## [3.0.5] - 2026-08-28

### Changed

- Updated the pre-commit hook configuration to use the latest version of the ai-prepare-commit-msg plugin, ensuring compatibility with its features and bugfixes, and potentially improving commit message suggestions and workflow reliability. [6ca859f3](https://github.com/electrocucaracha/yt-summarizer/commit/6ca859f394d088e7ed7cfd194ed974493842bd81)

## [3.0.4] - 2026-08-28

### Changed

- Updated several packages to their latest versions, including aiohappyeyeballs, aiohttp, annotated-types, anyio, beautifulsoup4, boto3, botocore, certifi, charset-normalizer, and others. [d2204b8e](https://github.com/electrocucaracha/yt-summarizer/commit/d2204b8e8731ad50f9c568a9446d41a6fe3152f2)

## [3.0.3] - 2026-08-28

### Fixed

- Resolves silent failures when upserting videos in Notion by requiring the Notion database ID to be set before the operation, and stabilizes test isolation by properly cleaning up temporary directories created for OKF client tests. [2b95cc32](https://github.com/electrocucaracha/yt-summarizer/commit/2b95cc32cd5baeb9fe4d214dc66e3af79c3095ee)

## [3.0.2] - 2026-08-28

### Changed

- Enabled more flexible and visible Dockerfile dependency management by replacing the Dockerfile-updater action with Renovate and updating the linter workflow to install Copilot CLI and set the required token. [c003dfc8](https://github.com/electrocucaracha/yt-summarizer/commit/c003dfc82a0b871a6376df2701a0eb6bca186e6a)

## [3.0.1] - 2026-08-28

### Changed

- Enabled automatic linting of documentation and commit messages to enforce style guidelines and improve consistency, with the Makefile now installing and running textlint during formatting and the changelog revised for consistent capitalization and wording. [1fb0ff1b](https://github.com/electrocucaracha/yt-summarizer/commit/1fb0ff1b88c7d55c264c20044bfa451149c89db5)

## [3.0.0] - 2026-08-28

### Removed

- Optimized the build process by switching to unpinned packages for gcc and musl-dev, improving compatibility with upstream images and reducing maintenance overhead, but potentially introducing minor differences in build environments. [528becf0](https://github.com/electrocucaracha/yt-summarizer/commit/528becf036496adabd848bcb38a32960cb7385e6)

## [2.2.0] - 2026-08-27

### Added

- Enabled comprehensive project documentation by introducing a CHANGELOG.md following Keep a Changelog and Semantic Versioning, and a .markdownlint.yml file relaxing specific linter rules to accommodate Jekyll front-matter and self-contained Markdown documents. [5a477d2b](https://github.com/electrocucaracha/yt-summarizer/commit/5a477d2b3ba0ab998674076d884d574dc01cec5b)

## [2.1.0] - 2026-08-27

### Added

- BREAKING: Enabled support for the Open Knowledge Format (OKF) storage backend, which allows the application to run without Notion credentials, storing results in a local "docs" directory by default, and requires explicit output_dir or Notion configuration to maintain compatibility with existing deployments. [682ccab5](https://github.com/electrocucaracha/yt-summarizer/commit/682ccab538d8295ce27f7a9314057c0c062a758e)

## [2.0.0] - 2026-08-27

### Removed

- Simplified the development and lint environments by removing redundant formatting tool pyink, as necessary formatting and style checks are already covered by tools like black, ruff, and isort. [2c576e28](https://github.com/electrocucaracha/yt-summarizer/commit/2c576e28f64948eec53e1648d1043245fcb4e4bf)

## [1.33.4] - 2026-08-27

### Changed

- Updated dependencies to their latest versions, ensuring compatibility and reducing maintenance burden through the inclusion of upstream bugfixes, security patches, and new features. [77b414fc](https://github.com/electrocucaracha/yt-summarizer/commit/77b414fc5302280f22e88abc2ae32b8681309107)

## [1.33.3] - 2026-05-15

### Changed

- Upgraded the update workflow to use the WORKFLOW_TOKEN for authentication, resolving PR creation failures and addressing CVE-2026-44431 and CVE-2026-44432. [39bee61f](https://github.com/electrocucaracha/yt-summarizer/commit/39bee61f12def9770f5c0d376aeede261c92f895)

## [1.33.2] - 2026-05-08

### Changed

- Updated the update workflow to use the `github.token` for creating pull requests, eliminating the need for the `WORKFLOW_TOKEN` secret. [6d63ed58](https://github.com/electrocucaracha/yt-summarizer/commit/6d63ed58ae9a55bb8ad3918a95167c16180f3989)

## [1.33.1] - 2026-05-06

### Changed

- Refined error handling in the transcript iterator to correctly process snippet objects and improved YouTube transcript API handling to address super-linter failures and stabilize the formatter workflow. [762bc849](https://github.com/electrocucaracha/yt-summarizer/commit/762bc84970b8c7b3c86a41263a877c7ca8df60c1)

## [1.33.0] - 2026-05-06

### Added

- Improved compatibility with multiple LLM providers and robustness when ingesting Notion data by enabling explicit API base resolution, Notion text normalization, and enhanced error handling throughout the summarization workflow. [271bb586](https://github.com/electrocucaracha/yt-summarizer/commit/271bb58690a6beed14b78b8aa9f7177c46c90757)

## [1.32.1] - 2026-05-06

### Changed

- Updated GitHub Actions to their latest versions, improving security and ensuring compatibility with upstream changes and bugfixes, while also enabling the update_versions.sh script to pin specific actions to prevent auto-updating when required. [662b5e4b](https://github.com/electrocucaracha/yt-summarizer/commit/662b5e4be43b0c33c6e7cd6cb05681d0476cbfd7)

## [1.32.0] - 2026-05-06

### Added

- Enabled translation features by introducing googletrans and updating multiple dependencies to newer versions, including httpx, h2, hpack, and hyperframe. [fc75447f](https://github.com/electrocucaracha/yt-summarizer/commit/fc75447f82e313f5a6f4c0230c428d7cb46cc838)

## [1.31.0] - 2026-05-06

### Added

- Enabled automated pre-commit checks for the repository, enforcing code quality and consistency before changes are committed through tools including whitespace trimming, YAML validation, Markdown formatting, and AI-driven commit message generation. [ad33c0ef](https://github.com/electrocucaracha/yt-summarizer/commit/ad33c0ef3ea2adc35fd82fc68fa0d9615657be45)

## [1.30.2] - 2026-04-24

### Changed

- Resolved Trivy vulnerability scan failures by updating the super-linter to version 8.6.0 and applying additional configuration changes to prevent crashes and suppress warnings. [716fbdcb](https://github.com/electrocucaracha/yt-summarizer/commit/716fbdcb8ba927b7f2850111cd322e3527c83906)

## [1.30.1] - 2026-04-24

### Fixed

- The update workflow now securely updates the Dockerfile in the check-dockerfile job using the WORKFLOW_TOKEN, replacing the need for the GITHUB_TOKEN. [39bb4dbd](https://github.com/electrocucaracha/yt-summarizer/commit/39bb4dbd644bcf02bd30af3f21cc4071164f97ef)

## [1.30.0] - 2026-04-14

### Added

- Enabled the MCP Dev Summit 2026 as a foundational infrastructure powering agentic AI, reflecting the ecosystem's rapid maturation into robust, intent-driven agent orchestration. [90081696](https://github.com/electrocucaracha/yt-summarizer/commit/90081696a4fd77e661388d4563361829fc9d6ec3)

## [1.29.5] - 2026-04-14

### Fixed

- Stabilized test execution by updating the pytest command to include doctest modules and modifying the linter workflow to exclude certain directories and disable validation for certain tools. [c3f6c8dd](https://github.com/electrocucaracha/yt-summarizer/commit/c3f6c8dd4bc5a182b06b3e358e0ab9428424cca7)

## [1.29.4] - 2026-04-14

### Changed

- Improved documentation clarity was enabled by updating docstrings to include examples. [f3750367](https://github.com/electrocucaracha/yt-summarizer/commit/f37503672b7a8213914bd73425b9ff551105b627)

## [1.29.3] - 2026-04-14

### Fixed

- Stabilized Markdown formatting by enforcing semantic line breaks in prose. [a8e83cb0](https://github.com/electrocucaracha/yt-summarizer/commit/a8e83cb09e3ef1754b45075d94a1bd18aba073ee)

## [1.29.2] - 2026-04-14

### Changed

- Enabled flexible configuration with local models via Ollama and cloud-based services through LiteLLM, and updated the README.md file to reflect the tool's latest features and functionality, including support for ingesting YouTube playlists, generating per-video summaries and main points, and producing executive summaries that synthesize the collection. [17d58924](https://github.com/electrocucaracha/yt-summarizer/commit/17d58924c99306b73e171ffd67df0671569c56a6)

## [1.29.1] - 2026-04-13

### Changed

- Optimized markdownlint configuration to prevent CI failures in summary-samples.md by introducing a minimal set of required overrides and ensuring compliance with markdownlint rules. [d972fbae](https://github.com/electrocucaracha/yt-summarizer/commit/d972fbae874733ae27cb5d9c8932781e997cfaa5)

## [1.29.0] - 2026-04-13

### Added

- The documentation set now includes the "Developer Productivity" playlist in its new location, allowing users to easily access and reference the reordered summary samples. [c93f74ce](https://github.com/electrocucaracha/yt-summarizer/commit/c93f74ce637bc488fb2a398d6a3efa18236aed82)

## [1.28.1] - 2026-04-12

### Fixed

- Stabilized documentation clarity by splitting long lines, replacing inconsistent terminology, and reflowing text to meet established guidelines and formatting limits. [bc6dca6c](https://github.com/electrocucaracha/yt-summarizer/commit/bc6dca6c023c9455d4d9b83b885be2d104ec3705)

## [1.28.0] - 2026-04-12

### Added

- Improved the documentation for the yt-summarizer project by introducing semantic breaks for Markdown prose, following the SEMBR guidelines, which enhances the readability of text and includes new examples of playlist summary samples. [83d26e72](https://github.com/electrocucaracha/yt-summarizer/commit/83d26e72966d1435a39de681ddf4670070494ef1)

## [1.27.0] - 2026-04-12

### Added

- Increased character limits for various summary types to improve summarization accuracy and efficiency, allowing for longer summaries in API and CLI usage, as well as internal service behavior, without introducing breaking changes or security risks. [6468d195](https://github.com/electrocucaracha/yt-summarizer/commit/6468d1950419ddd33369b4a19bd25f5bb49ce5bf)

## [1.26.0] - 2026-04-12

### Added

- Improved the summaries table in the README.md file to provide more comprehensive and structured descriptions of each event, enhancing user understanding and access to the information presented. [7421aa7b](https://github.com/electrocucaracha/yt-summarizer/commit/7421aa7b2a3a0c8f8d8478bff63cdfa044760df3)

## [1.25.1] - 2026-04-12

### Changed

- Updated dependencies to Python 3.13, affecting the `aiohappyeyeballs` and `aiohttp` packages with numerous wheel files updated for the new Python version. [9045666d](https://github.com/electrocucaracha/yt-summarizer/commit/9045666d83f077bcf09872b4b9198c4f27321629)

## [1.25.0] - 2026-04-12

### Added

- Enabled generation of executive summaries for YouTube playlists, allowing users to easily access a concise summary of the playlist content. [1ad79b39](https://github.com/electrocucaracha/yt-summarizer/commit/1ad79b390dc2cd2ed1d3e189def0a11bfcf4e568)

## [1.24.0] - 2026-04-12

### Added

- Enabled improved performance and reliability when fetching page properties from Notion databases by utilizing the data source query endpoint when available. [3c540669](https://github.com/electrocucaracha/yt-summarizer/commit/3c540669e8bc882bcc535798e0785ed03414e11a)

## [1.23.1] - 2026-04-12

### Fixed

- Resolved the documentation to include specific connection error messages for unreachable LLM endpoints and improved logging for troubleshooting the processing pipeline. [2e9a5c13](https://github.com/electrocucaracha/yt-summarizer/commit/2e9a5c1381d7021b928cd6c8e314d973ac7d1d3a)

## [1.23.0] - 2026-04-11

### Added

- Enabled the creation of high-quality software documentation and shell scripts through the introduction of documentation-writer and shell-scripting guidelines skills, and review-and-refactor and Makefile instructions. [a92141cc](https://github.com/electrocucaracha/yt-summarizer/commit/a92141cc35b42896c46201b581ab92d43e0f77f5)

## [1.22.4] - 2026-04-11

### Fixed

- Resolved the issue of secrets being outside of the environment by suppressing the corresponding warning in update.yml and updated Dockerfile to use the latest versions of gcc and musl-dev. [6dce804e](https://github.com/electrocucaracha/yt-summarizer/commit/6dce804ebc906714797b1a5421cb955fa4b3de76)

## [1.22.3] - 2026-03-25

### Fixed

- Artifact attestation on pull requests is now skipped, resolving a potential issue where the process would fail on PRs. [0f0739c2](https://github.com/electrocucaracha/yt-summarizer/commit/0f0739c26748085353c94d43bdfb8b04f7c8e67f)

## [1.22.2] - 2026-03-25

### Changed

- Improved the formatting and readability of the `__init__.py` and `notion.py` files by applying the `black/ruff` style and addressing pylint violations. [26add623](https://github.com/electrocucaracha/yt-summarizer/commit/26add623762663c3659353966bc1e3bebe84c7e7)

## [1.22.1] - 2026-03-25

### Fixed

- Simplified the YAML linter configuration to remove unnecessary line breaks, resulting in a minor improvement to the linter's efficiency without introducing breaking behavior, API or CLI changes, or security impact. [b5e65c0c](https://github.com/electrocucaracha/yt-summarizer/commit/b5e65c0cf2fbbfcbf5aae75e1c6a562ad7237860)

## [1.22.0] - 2026-03-25

### Added

- Introduced detailed playlist information to the CLI, including titles and video lists, with the `get_videos_from_playlist` method now returning a dictionary with 'title' and 'videos' keys. [945cfe37](https://github.com/electrocucaracha/yt-summarizer/commit/945cfe372d31a31e5fcea4d9e7511ece286a48e0)

## [1.21.2] - 2026-03-25

### Fixed

- Truncated text properties are now automatically shortened to 2000 characters when exceeding Notion's limit, with a warning logged to notify users of the change. [f9a08d3f](https://github.com/electrocucaracha/yt-summarizer/commit/f9a08d3f6d8007f58d9cf0a832ddb442d73ce306)

## [1.21.1] - 2026-03-25

### Changed

- Stabilized yamllint scanning for generated directories and super-linter failures by integrating yamllint config into the make fmt target and updating relevant configuration files. [1700b030](https://github.com/electrocucaracha/yt-summarizer/commit/1700b03035b7a064677b2ff15a251fbbc9933cbd)

## [1.21.0] - 2026-03-25

### Added

- Enabled a progress bar to be displayed when processing videos, allowing users to track the progress of video processing without introducing any breaking behavior or migration requirements. [90991b85](https://github.com/electrocucaracha/yt-summarizer/commit/90991b85cc7fb3a1e4855ad734532c679a720056)

## [1.20.1] - 2026-03-17

### Changed

- Stabilized the super-linter CI by resolving multiple linter and dependency issues, including updating action versions, adding docstrings to test files, fixing mypy type annotation errors, and standardizing formatting with .editorconfig and .ruff.toml files. [28339e40](https://github.com/electrocucaracha/yt-summarizer/commit/28339e401ad3b8fb4c000b200f03d34828448103)

## [1.20.0] - 2026-03-16

### Added

- Enabled support for processing multiple videos from a single YouTube playlist, improving the efficiency of the summarization pipeline and allowing users to process large collections of videos more easily. [3d23f2d9](https://github.com/electrocucaracha/yt-summarizer/commit/3d23f2d9a87d1c602f79ccd8d3ff743d8f453e46)

## [1.19.0] - 2026-03-08

### Added

- Enabled playlist processing for the YouTube summarizer, allowing it to extract video metadata from playlists and update the Notion database with video summaries. [61543ed0](https://github.com/electrocucaracha/yt-summarizer/commit/61543ed0554ee15a639bdab8a9aa3af5040cb529)

## [1.18.0] - 2026-03-07

### Added

- Enabled the use of a secure HTTPS request for installing the uvx tool in the tox environment for lint-check. [f40d64a0](https://github.com/electrocucaracha/yt-summarizer/commit/f40d64a0adf5fc192bf3a762952cfd6c27308115)

## [1.17.0] - 2026-03-07

### Added

- Introduce a new make test command that supersedes the uvx tox command in the CONTRIBUTING.md file, requiring contributors to use make test to execute all tests. [fb109c55](https://github.com/electrocucaracha/yt-summarizer/commit/fb109c55527afd704c5f2ea9d673b89c9e36a90f)

## [1.16.0] - 2026-03-07

### Added

- Enabled the enforcement of code style and formatting through the addition of linters including uvx, ruff, black, isort, and pyink, which requires running make fmt to apply the new rules and is reflected in the updated pyproject.toml file. [49ad2eca](https://github.com/electrocucaracha/yt-summarizer/commit/49ad2eca2bacefc9f9dcf1d2c53f7abab4b3ee20)

## [1.15.2] - 2026-03-06

### Changed

- Optimized CI linter checks to suppress known issues and enforce consistent formatting, resolving issues with Trivy, pylint, ruff, isort, and shellcheck. [1b3cead6](https://github.com/electrocucaracha/yt-summarizer/commit/1b3cead6b457b582d1e365ebb842dd9372252317)

## [1.15.1] - 2026-03-06

### Changed

- Simplified the handling of age-restricted YouTube videos by raising specific exceptions when encountering restricted or unavailable content. [49312b05](https://github.com/electrocucaracha/yt-summarizer/commit/49312b05dfbbea03d27e763f71000acf3a8aa7b7)

## [1.15.0] - 2026-03-06

### Added

- Enabled detailed documentation of the `process_playlist` method's processing flow and arguments through the addition of a docstring. [56549ebb](https://github.com/electrocucaracha/yt-summarizer/commit/56549ebb7b84aa9fe8e345838839ff431e7d63aa)

## [1.14.0] - 2026-03-06

### Added

- Enabled the summarizer to process YouTube playlists by introducing a new CLI option to specify the playlist URL to process. [ec1d04c1](https://github.com/electrocucaracha/yt-summarizer/commit/ec1d04c1a699cb01f6c7f870946f60d491db8e12)

## [1.13.0] - 2026-02-18

### Added

- Enabled a clean make target in the Makefile, allowing users to easily remove temporary files and directories generated during development and testing without any breaking changes or migration requirements. [d51aa81f](https://github.com/electrocucaracha/yt-summarizer/commit/d51aa81fbf5e9a0e58b95c6889dbe5b9a56d7b5b)

## [1.12.3] - 2026-02-18

### Fixed

- Resolved Kubernetes deployment configuration issues by adding a namespace, service account, and security context to the CronJob, resulting in improved security and compliance with Kubernetes best practices without requiring any migration steps or changing the API or CLI contract. [8c3ed26e](https://github.com/electrocucaracha/yt-summarizer/commit/8c3ed26ee572a3f3be3e34154cf6682fdef341fb)

## [1.12.2] - 2026-02-18

### Fixed

- Resolved issues with the GitHub Actions workflow for documentation by addressing lint problems and ensuring proper checking of documentation links and instructions. [4c48c39e](https://github.com/electrocucaracha/yt-summarizer/commit/4c48c39e16633244b0a64e7534920a4374fbb4f5)

## [1.12.1] - 2026-02-18

### Fixed

- Stabilized Python linting to improve code quality with no breaking behavior, API or CLI changes, security impact, or config schema changes. [ad14a634](https://github.com/electrocucaracha/yt-summarizer/commit/ad14a63470f0aeebcb46979d5d4df454f883194b)

## [1.12.0] - 2026-02-17

### Added

- Optimized the service to update only modified records, reducing unnecessary database updates and introducing a new API change where the `updated` flag is set to `True` when a video's title, summary, or main points are fetched or generated. [2c2f7dd6](https://github.com/electrocucaracha/yt-summarizer/commit/2c2f7dd6c56a573b6be6ef7060738cd51171276a)

## [1.11.2] - 2026-02-17

### Changed

- Updated the project's dependencies to use the latest available versions. [c47c9aec](https://github.com/electrocucaracha/yt-summarizer/commit/c47c9aec015cfde43dee04497fdeae389c057273)

## [1.11.1] - 2026-02-17

### Fixed

- Stabilized the Docker build environment by updating dependencies to use newer versions of gcc and musl-dev, requiring users who build the Docker image to rebuild with the updated dependencies. [aa5dc54e](https://github.com/electrocucaracha/yt-summarizer/commit/aa5dc54ee2bd1b5881f7bad8f130e9e14e4c8e75)

## [1.11.0] - 2026-02-17

### Added

- Enabled automated checks of documentation links and syntax, as well as the use of the runme CLI for development environment setup and process verification. [a7c58e84](https://github.com/electrocucaracha/yt-summarizer/commit/a7c58e8495a287a3a9e7cc09e55596c2dea0a5a9)

## [1.10.1] - 2026-02-16

### Fixed

- Resolved the build trigger branch for GitHub Actions workflows to use the standard "main" branch instead of "master", affecting users who rely on these workflows for automated builds with no migration steps required. [f545ffe2](https://github.com/electrocucaracha/yt-summarizer/commit/f545ffe28cc1a59b82caad4cf580030dc06b82fc)

## [1.10.0] - 2026-02-16

### Added

- Enabled support for deploying the application in a Kubernetes environment through the addition of a Kubernetes deployment resource. [e2e829d0](https://github.com/electrocucaracha/yt-summarizer/commit/e2e829d0028457aaf6ff799625fbe20f07877313)

## [1.9.2] - 2026-02-16

### Fixed

- The code formatting is now consistently applied to the project thanks to the automated execution of the `fmt` command on exit. [4e1dde7d](https://github.com/electrocucaracha/yt-summarizer/commit/4e1dde7d3b4db6740f847bfd2ae66ac448c609b3)

## [1.9.1] - 2026-02-16

### Fixed

- Resolved several linting issues across the project, including updating the Dockerfile to specify APK package versions, reformatted model.py to meet line length requirements, and refactored test files for improved import ordering, with no breaking changes. [8801dcbd](https://github.com/electrocucaracha/yt-summarizer/commit/8801dcbd4f59a09b34333183353d292d5db73337)

## [1.9.0] - 2026-02-16

### Added

- Enabled scheduled workflows to update versions in GitHub Actions and Dockerfile on Fridays at midnight, and also sync dependencies with uvx, with a manual review of updated versions required. [63e3d465](https://github.com/electrocucaracha/yt-summarizer/commit/63e3d465649eda79da907399ff25b3da0f27fbde)

## [1.8.0] - 2026-02-16

### Added

- Enabled the formatting of code according to specific style guides through the addition of a new target called `fmt` in the build process, resulting in improved code readability and consistency. [94c46dbe](https://github.com/electrocucaracha/yt-summarizer/commit/94c46dbe2a9f786b06cb3b30dca7e33d548b6ef4)

## [1.7.0] - 2026-02-16

### Added

- Introduced a diagram image in the README.md file to provide a visual representation of the tool's functionality. [e341c1ae](https://github.com/electrocucaracha/yt-summarizer/commit/e341c1ae20a5f4b4524dd8e5b950fae7734f58ed)

## [1.6.0] - 2026-02-16

### Added

- Enabled contributors to follow a standardized development process by introducing documentation outlining project coding style, testing requirements, and commit message format. [6a833d87](https://github.com/electrocucaracha/yt-summarizer/commit/6a833d877e7e7696d3e6c5a144698aed8fc08a6e)

## [1.5.0] - 2026-02-16

### Added

- Enabled GitHub Actions workflows to run automated code quality checks on push and pull requests, providing immediate feedback to developers through linter results and AI-driven recommendations for improvement. [3ac246f9](https://github.com/electrocucaracha/yt-summarizer/commit/3ac246f952b3e90e4ab077bcd30c049e3b6f6496)

## [1.4.0] - 2026-02-16

### Added

- Automated Docker image creation and publication is now enabled through a new workflow triggered on pushes to and pull requests to the main branch. [a553a03c](https://github.com/electrocucaracha/yt-summarizer/commit/a553a03c19b19fcd9ffdb8e2c8b0819e2dc52818)

## [1.3.0] - 2026-02-16

### Added

- Introduced the ability to store the Notion API token in a file, allowing users to provide their token through either a file or the NOTION_TOKEN environment variable. [84dc7f0b](https://github.com/electrocucaracha/yt-summarizer/commit/84dc7f0b71b4fcd0a303b92f7fd50b2270d2e390)

## [1.2.0] - 2026-02-16

### Added

- Enabled users to containerize the application by providing a Dockerfile that simplifies deployment and ensures consistent environments through a health check, minimal dependencies, and environment variable configuration. [9a0ff98a](https://github.com/electrocucaracha/yt-summarizer/commit/9a0ff98a6c01aefefa9d20bab476f0c834016ca8)

## [1.1.0] - 2026-02-16

### Added

- Enabled seamless integration with Notion to extract video titles and transcripts, and generate concise summaries using configurable language models. [bebcbf21](https://github.com/electrocucaracha/yt-summarizer/commit/bebcbf210b97628865b5a0ab6e3cc21594346b6c)

## [1.0.0] - 2026-02-15

### Added

- Enabled initial support for summarizing YouTube videos through a Python-based automation tool that integrates with Notion databases, extracts metadata and transcripts, and generates summaries using Large Language Models. [67debed3](https://github.com/electrocucaracha/yt-summarizer/commit/67debed3f03776325f4e3cd62021f310b21a53ad)
