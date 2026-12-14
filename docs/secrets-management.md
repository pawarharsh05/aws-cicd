# GitHub Actions Secrets Management

The deployment workflow authenticates to EC2 through SSH. Credentials belong in GitHub Actions secrets, not in the repository.

## Required repository secrets

| Name | Expected value |
| --- | --- |
| `EC2_HOST` | Public DNS name or IP of the intended EC2 instance |
| `EC2_USER` | SSH account used by the workflow |
| `EC2_KEY` | Private SSH key corresponding to an authorized public key |
| `TARGET_DIR` | Exact Nginx document-root directory |

Configure them under the repository's **Settings → Secrets and variables → Actions** page. Use repository-level secrets only when the workflow is intended to deploy to that repository's single environment.

## Handling requirements

- Never commit a private key, password, access token, or populated `.env` file.
- Do not echo secrets or pass them as command-line arguments unnecessarily.
- Restrict who can administer repository secrets and trigger production deployments.
- Rotate credentials after suspected exposure, staff changes, or loss of control of a workstation.
- Use a dedicated deployment identity rather than a personal administrator account.
- Prefer short-lived identity federation such as OIDC for AWS API access when the architecture supports it. The current workflow uses SSH to the EC2 host; OIDC does not replace that SSH connection by itself.
- Review workflow logs after deployment and avoid printing environment variables.

## Rotation checklist

1. Add the replacement public key to the intended EC2 account.
2. Update the `EC2_KEY` secret with the matching private key.
3. Run a controlled connectivity test.
4. Remove the old public key after the new key is confirmed.
5. Record the rotation date without recording the key material.
