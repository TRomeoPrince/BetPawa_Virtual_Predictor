# BPV Azure App Service deployment

Status: preparation only. This guide does not claim that Azure resources have
been created or that production data has been migrated.

## Why a custom Linux container

BPV is a Python FastAPI application. Its BetPawa public-feed adapter uses
Selenium with Chromium, and its SQLite database stores accounts, sessions,
subscriptions, prediction history, cached rounds and related records. A plain
static website or source-only deployment is not suitable.

The Azure image is defined separately in `Dockerfile.azure`; the existing
Dockerfile and Render configuration are intentionally untouched.

## Required Azure architecture

- Azure App Service for Linux, using a custom container.
- Azure Container Registry (ACR) to hold the image.
- One App Service instance initially. Do not scale out while SQLite is the
  production database.
- Linux App Service persistent storage enabled, with the database at
  `/home/data/predictor.db`.
- The Win Proof image directory defaults to a folder beside the database, so
  those uploads also remain under persistent `/home` storage.
- HTTPS public URL, set as `PREDICTOR_PUBLIC_BASE_URL`.

Linux custom-container storage under `/home` is not persistent by default.
Set `WEBSITES_ENABLE_APP_SERVICE_STORAGE=true`; otherwise BPV's startup
preflight refuses to start. See Microsoft's custom-container documentation:
https://learn.microsoft.com/en-us/azure/app-service/configure-custom-container

## App settings

Configure these in App Service > Settings > Environment variables:

| Name | Value |
| --- | --- |
| `WEBSITES_ENABLE_APP_SERVICE_STORAGE` | `true` |
| `WEBSITES_PORT` | `8000` |
| `PREDICTOR_DB_PATH` | `/home/data/predictor.db` |
| `PREDICTOR_HEADLESS_ONLY` | `1` |
| `PREDICTOR_PUBLIC_BASE_URL` | `https://<app-name>.azurewebsites.net` |
| `PREDICTOR_ADMIN_PASSWORD` | Strong private password, at least 12 characters |

Do not commit secrets or place them in source control. Use App Service
environment variables / Key Vault references for secrets. Configure
`PREDICTOR_PUBLIC_BASE_URL` to the final canonical HTTPS host before enabling
account sign-in and cross-origin checks.

## Deployment sequence

1. Create a Linux App Service plan that supports custom containers and a Web
   App for Containers. The Free shared tier is not the target for this
   Chromium-based persistent application.
2. Create an Azure Container Registry in the same subscription.
3. Enable the Web App's system-assigned managed identity and grant it
   `AcrPull` on the registry. Prefer managed identity over registry admin
   credentials.
4. Enable persistent App Service storage and set the app settings above.
5. Configure the Web App to use the image from ACR.
6. Build and push `Dockerfile.azure` to ACR from GitHub Actions, then update
   the Web App image to the new immutable commit tag.
7. Verify `/api/status`, login, admin access, prediction feed, database
   persistence after restart, and Win Proof image persistence.

## GitHub Actions prerequisites

A deployment workflow should use GitHub OIDC with Azure Login. Configure these
GitHub repository variables:

- `AZURE_RESOURCE_GROUP`
- `AZURE_ACR_NAME`
- `AZURE_WEBAPP_NAME`

Configure these GitHub repository secrets:

- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- `AZURE_SUBSCRIPTION_ID`

The Microsoft Entra application / managed identity must have a federated
credential for this exact GitHub repository and deployment branch, permission
to push to ACR, and permission to update the Web App. The Web App identity
needs `AcrPull`.

## Production data migration — mandatory before cutover

Do not point the new Azure app at an empty database and call it migrated.
Before switching the production domain:

1. Identify the active production deployment and its exact database volume.
2. Arrange a maintenance window and stop writes.
3. Create and verify a SQLite-consistent backup of the database and Win Proof
   files. Do not copy only the main `.db` file while SQLite WAL writes are
   active; use SQLite's backup API or a quiesced copy including required WAL
   state.
4. Restore the backup to Azure persistent storage.
5. Verify account login, subscriptions, payment requests, referrals, wallets,
   prediction history, admin records and Win Proof images.
6. Test restart persistence and backup/restore.
7. Only then plan DNS/domain cutover. Keep the previous host and backup intact
   until acceptance is complete.

## Operational limitation

SQLite is appropriate for the current single-instance design only when the
persistent storage and backup process are reliable. Do not enable multiple
App Service instances or autoscaling without a database architecture review.
