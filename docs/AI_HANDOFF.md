# AI Handoff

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
3. Record the final URLs in `../pocket-squeeze-ios/docs/release/app-store-connect.md`, then enter Support URL and Privacy Policy URL in App Store Connect. Marketing URL is optional.

Do not substitute another product's domain or repository. Do not click App Store Connect's final review-submission control.
