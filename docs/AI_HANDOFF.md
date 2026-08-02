# AI Handoff

## 2026-08-03 — 工作区目录迁移

- 正式项目路径迁移为 `/Users/weijianliu/project/iosapp/sites/pocket-squeeze-site`，Git 顶层目录已核对为该路径。
- 独立仓库基线为 `main` 分支 `02994def51479d34a86d41adf144b1353366ce47`，迁移前与 `origin/main` 一致且工作树干净；目录迁移未执行检出、重置或代码覆盖。
- 本次仅修正迁移后的跨项目文档链接，不修改站点页面或产品事实。
- 验证命令：`python3 scripts/validate_site.py`、`git diff --check`、`git rev-parse --show-toplevel`、`git status --short --branch`。
- 未覆盖风险：发布后仍需人工验证 `/`、`/privacy/`、`/support/` 的 HTTPS 匿名访问。
- 旧工作区根仓历史的恢复入口由工作区治理记录统一维护；不得从旧根仓检出覆盖本独立仓库。

> Updated: 2026-07-25
> Branch: `chore/app-store-connect-submission-skill`
> Status: site code and release identity complete; public deployment blocked on hosting target

## Completed

- Created a standalone, zero-dependency static site for Pocket Squeeze.
- Added responsive product, privacy, and support pages at `/`, `/privacy/`, and `/support/`.
- Aligned content with the iOS app: iPhone and iPad, 20 tactile materials, one free Bubble Wrap experience, non-consumable complete unlock, no accounts, ads, analytics, tracking, server, or cloud sync.
- Replaced the release placeholders with the user-confirmed support/privacy email `dylan120liu@gmail.com`, publisher `Dylan Liu`, and copyright notice `© 2026 Dylan Liu`.
- Added a deterministic validator for required paths, local links, placeholders, metadata, and privacy/support consistency.

## Publishing blockers

1. Confirm or create the dedicated hosting repository/domain and enable HTTPS publication.
2. Verify `/`, `/privacy/`, and `/support/` return HTTP 200 without login on mobile and desktop.
3. Record the final URLs in `../../../apps/pocket-squeeze-ios/docs/release/app-store-connect.md`, then enter Support URL and Privacy Policy URL in App Store Connect. Marketing URL is optional.

Do not substitute another product's domain or repository. Do not click App Store Connect's final review-submission control.
