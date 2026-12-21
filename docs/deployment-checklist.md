# Deployment Checklist

Use this checklist for each manual production deployment.

## Before deployment

- [ ] Confirm the intended repository and branch (`master`).
- [ ] Review the commits and changed files included in the release.
- [ ] Confirm the AWS account and EC2 target are correct.
- [ ] Confirm the instance is reachable and Nginx is healthy.
- [ ] Verify `EC2_HOST`, `EC2_USER`, `EC2_KEY`, and `TARGET_DIR` are configured.
- [ ] Confirm `TARGET_DIR` is an existing document root below `/var/www/`, not `/var/www` itself or a parent directory.
- [ ] Confirm the resolved document-root path remains below `/var/www/` (the workflow checks this before deletion).
- [ ] Back up the current site content and retain the backup until verification is complete.
- [ ] Review the remote deletion and copy commands in `.github/workflows/deploy.yml`.
- [ ] Confirm that a production deployment is approved.

## During deployment

- [ ] Open **Actions → Deploy Portfolio**.
- [ ] Select the intended branch.
- [ ] Enable the confirmation input only after all readiness checks pass.
- [ ] Watch the checkout, file-transfer, and remote-deployment steps.
- [ ] Stop and investigate unexpected output; do not repeatedly rerun a failing deployment without understanding the cause.

## After deployment

- [ ] Confirm the workflow completed successfully.
- [ ] Confirm Nginx is active on the EC2 host.
- [ ] Load the public site and verify its main content.
- [ ] Check that CSS and JavaScript files load successfully.
- [ ] Test the contact form through its configured provider, if that service is expected to be active.
- [ ] Check Nginx logs for unexpected errors.
- [ ] Keep the previous release backup until the new site is accepted.
