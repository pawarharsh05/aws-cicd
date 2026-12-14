# Portfolio Release Process

This document defines a repeatable process for preparing and deploying a portfolio release.

## 1. Prepare

- Make focused changes on a short-lived branch when practical.
- Review the diff for accidental credentials, generated files, and unrelated changes.
- Run the local site validation and unit tests described in [CONTRIBUTING.md](../CONTRIBUTING.md).
- Update documentation when the deployment behavior or operational requirements change.

## 2. Review

- Open a pull request against `master`.
- Describe the user-visible change and operational impact.
- Include screenshots for meaningful visual changes when useful.
- Confirm that automated validation passes.
- Obtain review before merging production-impacting changes.

## 3. Deploy

- Confirm that the AWS account and EC2 target are ready.
- Follow [deployment-checklist.md](deployment-checklist.md).
- Manually dispatch the **Deploy Portfolio** workflow from the intended branch.
- Enable the confirmation input only after verifying the target and backup.

## 4. Verify and close

- Confirm the workflow result and Nginx service status.
- Test the home page and static asset requests.
- Review logs for unexpected errors.
- Keep the previous deployment backup until the release is accepted.
- Record any incident or follow-up improvement as an issue or pull request.

A successful workflow run indicates that its steps completed; it is not a substitute for checking the website from a client browser.
