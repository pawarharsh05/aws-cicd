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

## Deploy to Amazon EC2

The GitHub Actions workflow in `.github/workflows/deploy.yml` runs on pushes to `master`. It transfers the website files to an EC2 host over SSH/SCP, copies them into the configured Nginx web root, and restarts Nginx.

Configure these repository Actions secrets before enabling deployment:

- `EC2_HOST`: EC2 public DNS name or IP.
- `EC2_USER`: SSH user for the instance.
- `EC2_KEY`: private SSH key used by the workflow.
- `TARGET_DIR`: Nginx document root on the instance.

Keep private keys and deployment credentials in GitHub Actions secrets. Never commit them to the repository.

## Project structure

```text
.
├── .github/workflows/deploy.yml
├── app.py                 # Optional Flask preview server
├── index.html             # Portfolio page
├── css/styles.css
├── js/script.js
└── requirements.txt       # Flask preview dependency
```

## Featured project areas

The portfolio highlights SecureRAG, secure software supply-chain automation, Amazon EKS/ECS deployments, Terraform, and observability projects.

## Deployment notes

The EC2 workflow currently copies static website assets and restarts Nginx; it does not deploy the Flask preview server. The workflow requires a reachable EC2 instance, a correctly configured SSH key, and an existing Nginx document root.
