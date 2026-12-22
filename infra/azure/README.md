# BPV Azure VM infrastructure files

These files are for a single Ubuntu 24.04 Azure VM deployment.

- `cloud-init.yaml` installs Docker, formats and mounts the attached data disk
  at `/var/lib/bpv/data`, and starts Caddy as the reverse proxy.
- `deploy.sh` deploys a versioned BPV container image only when the runtime
  environment file exists and the data disk is mounted.
- `Caddyfile` starts in HTTP-only mode for initial IP-based verification.
  Switch to the verified BPV hostname only after DNS is ready; Caddy can then
  provision HTTPS automatically.

Before deploying, create `/etc/bpv/bpv.env` as root with at least:

```dotenv
BPV_AZURE_VM=true
PREDICTOR_DB_PATH=/var/lib/bpv/data/predictor.db
PREDICTOR_ADMIN_PASSWORD=<unique-secret-of-at-least-12-characters>
PREDICTOR_HEADLESS_ONLY=1
CHROME_BIN=/usr/bin/chromium
CHROMEDRIVER_PATH=/usr/bin/chromedriver
```

Set `PREDICTOR_PUBLIC_BASE_URL=https://<canonical-host>` after the final HTTPS
hostname is configured. Keep this file root-owned and mode 0600. Never commit
it or paste its contents into chat.
