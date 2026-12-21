# EC2 Deployment Runbook

Last reviewed: 2026-12-22

This project publishes a static portfolio to an Nginx document root on an EC2 instance. The GitHub Actions workflow is manual-only: `.github/workflows/deploy.yml`.

## 1. Before you deploy

- Confirm that the AWS account and intended EC2 instance are active.
- Confirm that the instance is reachable over SSH from GitHub-hosted runners.
- Confirm that Nginx is installed and that its service is healthy.
- Confirm the repository Actions secrets are configured:
  - `EC2_HOST`: public DNS name or IP address of the instance.
  - `EC2_USER`: SSH account used by the workflow.
  - `EC2_KEY`: private SSH key for that account.
  - `TARGET_DIR`: an existing Nginx document-root directory below `/var/www/` (for example, `/var/www/html`).
- Verify that the SSH account can write to the staging directory and that the workflow's `sudo` commands are permitted.
- Back up the current site before replacing it.

Never put a private key or other credential in the repository, workflow logs, or this document.

## 2. Understand what the workflow changes

The workflow transfers only `index.html`, `css/`, and `js/` to `/home/ubuntu/aws-cicd` on the instance. Before deleting files, the remote script checks that `TARGET_DIR` is set, exists, and resolves to a directory below `/var/www/`. It then removes the contents of that directory, copies the three site assets into it, restarts Nginx, and checks the Nginx service status.

The workflow does not deploy or start the optional Flask preview server in `app.py`. The production site is served by Nginx as static files.

**Important:** deployment replaces the contents of `TARGET_DIR`. Configure it to the exact Nginx document root, not `/var/www` itself or a parent directory. The workflow rejects paths outside `/var/www/` and paths whose resolved location escapes that directory. Preserve a backup before deployment.

## 3. Run the deployment

1. Open the repository's **Actions** tab.
2. Select **Deploy Portfolio**.
3. Choose **Run workflow** and the intended branch (normally `master`).
4. Set **Confirm AWS account active** only after completing the pre-deployment checks above.
5. Start the workflow and inspect each step. Do not treat a successful file transfer alone as proof that the website is healthy.

## 4. Verify the result

After the workflow completes:

- Confirm the **Deploy on EC2** step reports the Nginx service as active.
- Open the portfolio URL over HTTPS (or HTTP if TLS has not been configured) and verify that the home page loads.
- Check that CSS and JavaScript assets load without 404 responses in the browser's developer tools.
- If the site is unavailable, connect to the instance and inspect:
  ```bash
  sudo systemctl status nginx --no-pager
  sudo nginx -t
  sudo journalctl -u nginx -n 50 --no-pager
  ```

## 5. Rollback

If the new site is unhealthy, restore the backup of the previous document-root contents, then validate and reload Nginx:

```bash
sudo nginx -t
sudo systemctl reload nginx
sudo systemctl status nginx --no-pager
```

Use the actual backup path created during the pre-deployment step. Do not delete the backup until the restored site has been verified.

## 6. Scope and limitations

This runbook describes the current workflow. It does not create backups, configure TLS, or roll back deployments automatically. Those would be separate improvements to the pipeline.
