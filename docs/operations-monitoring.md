# Basic Nginx Operations and Monitoring

The portfolio is served as static content by Nginx on EC2. These checks help establish whether the web server and its document root are operating normally.

## Service health

```bash
sudo systemctl is-active nginx
sudo systemctl status nginx --no-pager
```

## Configuration validation

Run the syntax check before applying Nginx configuration changes:

```bash
sudo nginx -t
```

## Logs

Common log locations on Debian/Ubuntu-based systems are:

- Access log: `/var/log/nginx/access.log`
- Error log: `/var/log/nginx/error.log`

Inspect recent entries:

```bash
sudo tail -n 50 /var/log/nginx/access.log
sudo tail -n 50 /var/log/nginx/error.log
sudo journalctl -u nginx -n 50 --no-pager
```

The exact log paths can differ by distribution and Nginx configuration.

## External availability check

From a trusted workstation, request the configured site URL and inspect the HTTP status:

```bash
curl -I https://YOUR_DOMAIN
```

Replace the placeholder with the actual configured domain. Do not commit environment-specific hostnames or private endpoints unless they are intentionally public.

## Operational signals to watch

- Nginx service state and restart frequency.
- HTTP 4xx and 5xx response rates.
- Disk usage on the EC2 instance.
- TLS certificate expiry, when HTTPS is configured.
- Failed SSH/SCP deployment attempts.

The repository does not currently provision centralized monitoring or alerting; these are operational recommendations, not deployed services.
