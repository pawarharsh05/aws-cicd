# Security Policy

## Supported scope

This repository contains a static portfolio website and a GitHub Actions workflow for deployment to an EC2 host. Security reports may cover the site, repository configuration, deployment workflow, or documented operational process.

## Reporting a vulnerability

Please do not disclose credentials, private keys, or exploitable vulnerability details in a public issue.

Use GitHub's private vulnerability reporting feature for this repository when it is enabled. Otherwise, contact the repository owner through the contact options on the GitHub profile and include a concise description, affected path, impact, and safe reproduction steps.

Do not include live secret values or personal data in the report. Allow reasonable time for investigation and remediation before public disclosure.

## Secret exposure

If a credential is exposed, revoke or rotate it immediately through the service that issued it. Removing the value from the latest commit is not sufficient because it may remain in Git history, logs, forks, or caches.
