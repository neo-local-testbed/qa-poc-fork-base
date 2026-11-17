# neo-local-review-fixture

Test fixture for Neo **local** GitHub flows.

- Only the GitHub App `neocodereview` is installed on the `neo-local-testbed` org, so every event here goes to a local Neo stack (webhook on :8083) and nowhere else.
- Never install another Neo app here. Prod uses `neo-prod-testbed/neo-prod-review-fixture`.

Open a PR on a fresh branch for each test run.
