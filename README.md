# Harsh Pawar — Cloud & DevOps Portfolio

A responsive portfolio website highlighting hands-on projects in cloud infrastructure, DevOps automation, CI/CD, container platforms, and observability.

## Run locally

The site is static HTML, CSS, and JavaScript. No package installation or build step is required.

```bash
python3 -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000).

An optional Flask preview is available through `app.py`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Validate changes

Create a virtual environment, install the preview-server dependencies, and run the repository checks before opening a pull request:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/validate_site.py
```

The validation workflow runs on pushes and pull requests targeting `master`. It checks local HTML references in `href`, `src`, `srcset`, video `poster`, and object `data` attributes, then executes the unit tests. External URLs are not fetched.

## Deploy to Amazon EC2

The GitHub Actions workflow in `.github/workflows/deploy.yml` is manual-only. It transfers the website files to an EC2 host over SSH/SCP, copies them into the configured Nginx web root, and restarts Nginx.

Configure these repository Actions secrets before enabling deployment:

- `EC2_HOST`: EC2 public DNS name or IP.
- `EC2_USER`: SSH user for the instance.
- `EC2_KEY`: private SSH key used by the workflow.
- `TARGET_DIR`: Nginx document root on the instance.

Keep private keys and deployment credentials in GitHub Actions secrets. Never commit them to the repository. The deployment workflow has a confirmation input and should only be run after checking the target account, instance, and document root.

## Project structure

```text
.
├── .github/workflows/     # Validation and manual deployment workflows
├── app.py                 # Optional Flask preview server
├── css/styles.css         # Site styles
├── docs/                  # Architecture and operational runbooks
├── index.html             # Portfolio page
├── js/script.js           # Browser interactions
├── scripts/               # Repository validation tools
├── tests/                 # Unit tests
└── requirements.txt       # Flask preview dependency
```

## Operational documentation

- [Deployment runbook](docs/deployment-runbook.md)
- [Deployment architecture](docs/architecture.md)
- [AWS prerequisites](docs/aws-prerequisites.md)
- [Deployment checklist](docs/deployment-checklist.md)
- [Secrets management](docs/secrets-management.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Operations and monitoring](docs/operations-monitoring.md)
- [Rollback guide](docs/rollback-guide.md)
- [Release process](docs/release-process.md)

See [CONTRIBUTING.md](CONTRIBUTING.md) for local development and validation instructions, and [SECURITY.md](SECURITY.md) for security reporting guidance.

## Featured project areas

The portfolio highlights SecureRAG, secure software supply-chain automation, Amazon EKS/ECS deployments, Terraform, and observability projects.

## Deployment notes

The EC2 workflow currently copies static website assets and restarts Nginx; it does not deploy the Flask preview server. The workflow requires a reachable EC2 instance, a correctly configured SSH key, and an existing Nginx document root. It currently does not implement automated backups or rollback.
