# BPV on Microsoft Azure

Status: deployment preparation. No Azure resources have been provisioned and no production data has been migrated by this change.

## Why Azure Linux VM, not App Service

BPV is a Python FastAPI application that runs Selenium/Chromium and stores accounts, sessions, subscriptions, prediction history, cached rounds and Win Proof uploads in SQLite. Its database initialization enables SQLite WAL mode.

Azure App Service Linux custom-container persistence uses shared /home storage. SQLite's WAL mode is explicitly unsupported on network filesystems. Using that storage for the live BPV database risks database locking and integrity problems. SQLite requires all WAL clients to share local memory on the same host. See https://sqlite.org/wal.html.

Therefore the safest first Azure deployment is a **single Ubuntu Linux VM** with Docker and a separate attached Azure managed data disk formatted with a local filesystem (ext4). The database and Win Proof uploads will live on that disk. Do not attach multiple VMs to the same SQLite data directory and do not scale this deployment horizontally.

## Proposed resources

- One Ubuntu 24.04 LTS VM, initially Standard_B2s (2 vCPU / 4 GiB RAM).
- One Standard SSD managed data disk (64 GiB initially) mounted at /var/lib/bpv/data.
- Docker container built from Dockerfile.azure.
- Caddy reverse proxy for HTTPS once the BPV hostname points to the VM.
- Network Security Group: allow inbound TCP 80/443; restrict SSH (22) to the administrator's IP or use Azure Bastion/Run Command.
- One VM only while SQLite remains the database.

The VM size and disk SKU should be checked against the region and subscription before creation. Do not create a public SSH rule open to the entire internet.


## Provisioning scripts

The infrastructure scripts are in `infra/azure/`.

First, create an SSH key on your Windows PC (keep the private key on that PC):

```powershell
ssh-keygen -t ed25519 -f "$HOME\.ssh\bpv-azure" -N ""
Get-Content "$HOME\.ssh\bpv-azure.pub"
```

Copy the **public key line only**. Get your current public IP:

```powershell
(Invoke-RestMethod https://api.ipify.org).Trim()
```

Open Azure Cloud Shell (Bash), clone this deployment branch, and set the two values. Paste your own IP with `/32` and the public key line you copied:

```bash
git clone --branch deployment/azure-app-service-20261222 https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor.git
cd BetPawa_Virtual_Predictor
export ADMIN_IP_CIDR="YOUR_PUBLIC_IP/32"
export SSH_PUBLIC_KEY_CONTENT="PASTE_PUBLIC_KEY_LINE_HERE"
bash infra/azure/provision.sh
```

The script creates an Ubuntu VM, a 64 GiB data disk, an ACR Basic registry and a network security group. It allows SSH only from your supplied IP and opens HTTP/HTTPS. Resource creation incurs Azure charges, so review the selected resource names, region and VM size before running it.

After the VM is provisioned and cloud-init finishes, connect from your Windows PC using the private key:

```powershell
ssh -i "$HOME\.ssh\bpv-azure" bpvadmin@VM_PUBLIC_IP
```

On the VM, create the private runtime file:

```bash
sudo install -o root -g root -m 0600 /dev/null /etc/bpv/bpv.env
sudo nano /etc/bpv/bpv.env
```

Use the environment variables in the Container configuration section. Generate a unique admin password locally; do not send it in chat or commit it. The file must include `BPV_AZURE_VM=true` and `PREDICTOR_DB_PATH=/var/lib/bpv/data/predictor.db`.

Back in Azure Cloud Shell, run `bash infra/azure/setup-github-oidc.sh` after exporting `RESOURCE_GROUP`, `VM_NAME` and `ACR_NAME` to match the resources you created. The script creates a federated GitHub deployment identity and prints the identifiers to add as repository secrets and variables. It does not create a client secret.

## Container configuration

| Variable | Value |
| --- | --- |
| BPV_AZURE_VM | true |
| PREDICTOR_DB_PATH | /var/lib/bpv/data/predictor.db |
| PREDICTOR_ADMIN_PASSWORD | Unique secret, at least 12 characters |
| PREDICTOR_HEADLESS_ONLY | 1 |
| CHROME_BIN | /usr/bin/chromium |
| CHROMEDRIVER_PATH | /usr/bin/chromedriver |
| PREDICTOR_PUBLIC_BASE_URL | Set to the final HTTPS domain after DNS is ready |

The host data disk must be mounted at /var/lib/bpv/data and bind-mounted to the same path inside the container. The Win Proof directory defaults to a subdirectory beside the database, so uploaded images remain on the data disk.

Never commit passwords, connection strings, SSH private keys or Azure credentials. Store runtime secrets in a root-readable environment file on the VM or Azure Key Vault.

## Deployment sequence

1. Provision the VM and attached managed disk.
2. Install Docker and mount/format the data disk at /var/lib/bpv/data.
3. Create the runtime environment file with the required settings.
4. Build and deploy the Azure container without changing the current production DNS.
5. Test /api/status, admin login, normal account login, predictions, Selenium/Chromium feed access, account/subscription records and Win Proof uploads.
6. Restart the VM and verify the database and uploaded images remain intact.
7. Configure HTTPS and test secure cookies, same-origin protections and all login/write flows.
8. Back up and restore-test production data before planning the domain cutover.

## Production data migration — mandatory

The repository's current production documentation identifies https://bpvirtual.cc.cd/ as the existing public site. Do not overwrite its DNS or assume the latest local data equals production data.

Before cutover:
- Confirm the currently active host and exact database location.
- Schedule a maintenance window and stop writes.
- Take a SQLite-consistent backup using SQLite's backup API or a quiesced database copy. Do not copy only the main .db while WAL writes are active.
- Back up the Win Proof upload directory together with the database.
- Restore to the Azure managed disk and verify accounts, subscriptions, purchase requests, referrals, wallets, prediction history, admin data and uploaded proof images.
- Test backup restoration and VM restart persistence.
- Keep the previous deployment and verified backup intact until acceptance.

## GitHub deployment automation

The repository includes `.github/workflows/azure-vm-deploy.yml`. After Azure resources are created, configure these GitHub repository variables:

- `AZURE_RESOURCE_GROUP`
- `AZURE_ACR_NAME`
- `AZURE_VM_NAME`

Configure these GitHub repository secrets:

- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- `AZURE_SUBSCRIPTION_ID`

Create a Microsoft Entra federated credential for this exact GitHub repository and the deployment branch/ref used to run the workflow. Grant the GitHub identity permission to push to ACR and invoke VM Run Command. Enable the VM's system-assigned managed identity and grant it `AcrPull` on the registry. The workflow is manual (`workflow_dispatch`) and does not run until these values and permissions are configured.

Do not add long-lived Azure credentials or SSH private keys to source control.
