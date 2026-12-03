# Security Policy

## Scope

AI-CORE INTELLIGENCE is an early-stage research and software framework.

## Reporting a vulnerability

Do not publish secrets, access tokens, private user data, or exploit details in public issues.
Ask the repository maintainer for a private reporting channel before sharing sensitive
security information.

## Safe development rules

- Never commit API keys, passwords, tokens, or private configuration files.
- Use environment variables for local secrets.
- Validate input at API boundaries.
- Do not expose an unauthenticated development API to the public internet.
- Review dependencies and their licenses before adding them.
- Test changes before release.
