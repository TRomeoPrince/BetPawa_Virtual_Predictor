#!/usr/bin/env bash
set -euo pipefail

: "${RESOURCE_GROUP:?Set RESOURCE_GROUP}"
: "${VM_NAME:?Set VM_NAME}"
: "${ACR_NAME:?Set ACR_NAME}"
GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-TRomeoPrince/BetPawa_Virtual_Predictor}"
APP_DISPLAY_NAME="${APP_DISPLAY_NAME:-BPV GitHub Azure Deployment}"

if ! az account show >/dev/null 2>&1; then
  az login
fi

APP_OBJECT_ID=$(az ad app create --display-name "$APP_DISPLAY_NAME" --query id -o tsv)
CLIENT_ID=$(az ad app show --id "$APP_OBJECT_ID" --query appId -o tsv)
SP_OBJECT_ID=$(az ad sp create --id "$CLIENT_ID" --query id -o tsv)
TENANT_ID=$(az account show --query tenantId -o tsv)
SUBSCRIPTION_ID=$(az account show --query id -o tsv)
ACR_ID=$(az acr show --resource-group "$RESOURCE_GROUP" --name "$ACR_NAME" --query id -o tsv)
VM_ID=$(az vm show --resource-group "$RESOURCE_GROUP" --name "$VM_NAME" --query id -o tsv)

FEDERATED_CREDENTIAL=$(cat <<EOF
{"name":"github-bpv-main","issuer":"https://token.actions.githubusercontent.com","subject":"repo:$GITHUB_REPOSITORY:ref:refs/heads/main","description":"GitHub Actions BPV deployment from main","audiences":["api://AzureADTokenExchange"]}
EOF
)
az ad app federated-credential create --id "$APP_OBJECT_ID" --parameters "$FEDERATED_CREDENTIAL" >/dev/null

az role assignment create --assignee-object-id "$SP_OBJECT_ID" --assignee-principal-type ServicePrincipal --role AcrPush --scope "$ACR_ID" >/dev/null
az role assignment create --assignee-object-id "$SP_OBJECT_ID" --assignee-principal-type ServicePrincipal --role Reader --scope "$ACR_ID" >/dev/null
az role assignment create --assignee-object-id "$SP_OBJECT_ID" --assignee-principal-type ServicePrincipal --role "Virtual Machine Contributor" --scope "$VM_ID" >/dev/null

cat <<EOF
Create these GitHub repository secrets:
AZURE_CLIENT_ID=$CLIENT_ID
AZURE_TENANT_ID=$TENANT_ID
AZURE_SUBSCRIPTION_ID=$SUBSCRIPTION_ID

Create these GitHub repository variables:
AZURE_RESOURCE_GROUP=$RESOURCE_GROUP
AZURE_ACR_NAME=$ACR_NAME
AZURE_VM_NAME=$VM_NAME

The federated credential trusts $GITHUB_REPOSITORY on refs/heads/main only.
EOF
