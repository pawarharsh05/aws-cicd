# Manual EC2 Rollback Guide

The current GitHub Actions deployment workflow does not implement automatic rollback. Rollback therefore requires restoring a known-good copy of the Nginx document root on the EC2 host.

## Before a deployment

Create a backup outside the live document root. For example, after confirming the correct path and permissions:

```bash
sudo mkdir -p /var/backups/portfolio
sudo cp -a /var/www/html /var/backups/portfolio/html-$(date +%Y%m%d-%H%M%S)
```

Replace `/var/www/html` with the actual value configured as `TARGET_DIR`. Do not copy this example blindly if the Nginx document root is different.

## Restore a backup

1. Identify the backup that corresponds to the last known-good release.
2. Confirm the live document-root path and backup path before changing files.
3. Preserve the currently deployed version if it may be needed for investigation.
4. Restore the backup contents using an administrator-approved procedure.
5. Validate the Nginx configuration and reload the service.

```bash
sudo nginx -t
sudo systemctl reload nginx
sudo systemctl status nginx --no-pager
```

6. Open the site and verify the home page and static assets.

## Important

Do not remove a backup until the restored website has been verified. The example backup command is a starting point, not an automated feature of this repository. A future pipeline improvement could create versioned release directories and atomically switch a symlink, reducing the risk of partially copied content.
