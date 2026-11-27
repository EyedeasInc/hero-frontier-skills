# Copilot instructions for <repository>

## What this is
<One or two sentences: what the system does and who uses it.>

## Layout
- `src/<app>/`: <what lives here>
- `tests/`: <unit and integration tests>
- `infra/`: <infrastructure as code>
- Generated code in `<path>` is not edited by hand.

## Build, lint and test
Run these from the repository root. They work on a clean machine.

```bash
<restore command>
<build command>
<lint command>
<test command>
```

## Definition of done
- New or changed behavior has tests, and the full test command passes.
- Lint passes with no new warnings.
- Public interfaces are documented.
- No secrets, keys or environment identifiers in code or config. Use placeholders such as `<envUrl>`.

## Always
- Follow the patterns already used in the nearest folder before inventing a new one.
- Keep changes small and focused on the issue.
- Say what you could not verify.

## Never
- Change files under `<protected paths>`.
- Add a dependency without saying why in the pull request.
- Disable a test, a check or a security rule to make the build pass.

More specific rules for some folders are in `.github/instructions/`.
