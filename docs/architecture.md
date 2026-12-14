# Deployment Architecture

## Runtime architecture

The production portfolio is a static website served by Nginx on an Amazon EC2 instance. The deploy workflow transfers the site's HTML, CSS, and JavaScript from GitHub Actions to a staging directory on the instance, then copies those assets into the configured Nginx document root.

```text
Developer
   |
   | push / maintain source
   v
GitHub repository (master)
   |
   | manually dispatch workflow
   v
GitHub Actions runner
   |
   | SSH + SCP using Actions secrets
   v
EC2 staging directory (/home/ubuntu/aws-cicd)
   |
   | copy site assets to TARGET_DIR
   v
Nginx document root ---> Visitor's browser
```

## Repository components

| Path | Responsibility |
| --- | --- |
| `index.html` | Portfolio page and content |
| `css/styles.css` | Responsive presentation |
| `js/script.js` | Scroll effects and contact form submission |
| `app.py` | Optional Flask preview server |
| `.github/workflows/deploy.yml` | Manual EC2 deployment workflow |
| `docs/` | Operational and deployment documentation |

## Deployment boundaries

The production workflow deploys static assets only. It does not install Python dependencies, start Flask, provision AWS resources, configure DNS/TLS, or create an automatic rollback. The EC2 instance, Nginx virtual host, SSH access, and GitHub Actions secrets must already be configured.

The workflow uses a manual confirmation input before the deploy job runs. Keep deployment manual until the target account, instance, and document root have been verified.
