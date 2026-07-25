# AI Handoff

> Updated: 2026-07-25
> Branch: `chore/app-store-connect-submission-skill`
> Status: site code complete; public deployment blocked on verified identity/contact and hosting target

## Completed

- Created a standalone, zero-dependency static site for Pocket Squeeze.
- Added responsive product, privacy, and support pages at `/`, `/privacy/`, and `/support/`.
- Aligned content with the iOS app: iPhone and iPad, 20 tactile materials, one free Bubble Wrap experience, non-consumable complete unlock, no accounts, ads, analytics, tracking, server, or cloud sync.
- Added a deterministic validator for required paths, local links, placeholders, metadata, and privacy/support consistency.

## Publishing blockers

1. Replace `SUPPORT_EMAIL_REQUIRED` with the real monitored support/privacy email.
2. Replace `PUBLISHER_NAME_REQUIRED` with the legal publisher/copyright identity confirmed for App Store Connect.
3. Confirm or create the dedicated hosting repository/domain and enable HTTPS publication.
4. Verify `/`, `/privacy/`, and `/support/` return HTTP 200 without login on mobile and desktop.
5. Record the final URLs in `../pocket-squeeze-ios/docs/release/app-store-connect.md`, then enter Support URL and Privacy Policy URL in App Store Connect. Marketing URL is optional.

Do not use Event Voice Booth's publisher, email, domain, or repository as a substitute. Do not click App Store Connect's final review-submission control.
