# AWS EC2 Deployment Prerequisites

This repository deploys an existing static site to an already-provisioned EC2 host. It does not create the instance or configure the AWS account.

## AWS and instance readiness

- Confirm the correct AWS account and region before working on the instance.
- Confirm the intended EC2 instance is running and its public DNS name or IP is current.
- Confirm the instance has a supported Linux image and Nginx installed.
- Confirm the instance security group allows SSH only from trusted administrator or runner egress ranges where practical.
- Allow inbound web traffic only for the protocols configured on the Nginx host (normally TCP 80 and/or 443).
- Confirm the instance has sufficient disk space and that the Nginx document root is known.
- Confirm the SSH user has the minimum permissions needed for the staging directory, Nginx document root, and service restart.

## Workflow inputs

The deploy workflow expects these GitHub Actions repository secrets:

| Secret | Purpose |
| --- | --- |
| `EC2_HOST` | EC2 public DNS name or IP |
| `EC2_USER` | SSH account |
| `EC2_KEY` | Private key for that account |
| `TARGET_DIR` | Nginx document-root path |

Do not place secret values in documentation, workflow inputs, shell history, or commit messages.

## Before first deployment

1. Verify that SSH access works from the intended GitHub Actions runner network.
2. Verify that Nginx serves the expected document root.
3. Back up existing document-root content.
4. Check the workflow's remote commands and confirm `TARGET_DIR` is correct.
5. Run a deployment only after reviewing the checklist in [deployment-runbook.md](deployment-runbook.md).
