# Deployment Troubleshooting

Use these checks to isolate common failures in the manual EC2 deployment.

## SSH connection fails

Check that `EC2_HOST` resolves to the current instance, the instance is running, the SSH username is correct, and the matching public key is authorized for that user. Confirm that network rules permit SSH from the runner. Do not paste private keys into logs or issue comments.

## SCP transfer fails

Confirm the remote staging directory exists or can be created by the SSH user. Check available disk space and directory ownership. Review the action log for the failing source or destination path.

## Copy or permission errors

Verify that `TARGET_DIR` is the intended Nginx document root and that the remote account can run the required privileged commands. Avoid broad permission changes such as making the whole web root world-writable.

## Nginx does not start

Connect to the EC2 host and run:

```bash
sudo nginx -t
sudo systemctl status nginx --no-pager
sudo journalctl -u nginx -n 50 --no-pager
```

Correct configuration or file-permission errors before reloading Nginx.

## Website loads without styling or scripts

Open the browser developer tools and inspect the Network tab. Confirm that `css/styles.css` and `js/script.js` return successful responses. Check that the files were copied into the expected document-root subdirectories.

## Contact form does not submit

The form uses an external Formspree endpoint. Check browser network errors, provider availability, and the form configuration. A successful static-site deployment does not prove that the external form service is configured correctly.
