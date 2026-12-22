#!/usr/bin/env bash
set -euo pipefail

: "${ADMIN_IP_CIDR:?Set ADMIN_IP_CIDR to your public IP in CIDR form, e.g. 203.0.113.10/32}"
SSH_KEY_TEMP=""
if [[ -n "${SSH_PUBLIC_KEY_CONTENT:-}" ]]; then
  SSH_KEY_TEMP=$(mktemp)
  printf '%s\n' "$SSH_PUBLIC_KEY_CONTENT" > "$SSH_KEY_TEMP"
  SSH_PUBLIC_KEY="$SSH_KEY_TEMP"
elif [[ -z "${SSH_PUBLIC_KEY:-}" ]]; then
  echo "Set SSH_PUBLIC_KEY_CONTENT to your public key text or SSH_PUBLIC_KEY to its file path." >&2
  exit 1
fi
if [[ -n "$SSH_KEY_TEMP" ]]; then
  trap 'rm -f "$SSH_KEY_TEMP"' EXIT
fi

LOCATION="${LOCATION:-southafricanorth}"
RESOURCE_GROUP="${RESOURCE_GROUP:-rg-bpv-azure}"
VM_NAME="${VM_NAME:-bpv-azure-vm}"
NSG_NAME="${NSG_NAME:-nsg-bpv-azure}"
ACR_NAME="${ACR_NAME:-bpv$(date +%s)}"
ADMIN_USERNAME="${ADMIN_USERNAME:-bpvadmin}"

if ! az account show >/dev/null 2>&1; then
  az login
fi

az group create --name "$RESOURCE_GROUP" --location "$LOCATION" >/dev/null
az acr create --resource-group "$RESOURCE_GROUP" --name "$ACR_NAME" --sku Basic --admin-enabled false >/dev/null
az network nsg create --resource-group "$RESOURCE_GROUP" --name "$NSG_NAME" --location "$LOCATION" >/dev/null

az network nsg rule create --resource-group "$RESOURCE_GROUP" --nsg-name "$NSG_NAME" --name Allow-SSH-Admin --priority 1000 --direction Inbound --access Allow --protocol Tcp --source-address-prefixes "$ADMIN_IP_CIDR" --source-port-ranges '*' --destination-port-ranges 22 >/dev/null
az network nsg rule create --resource-group "$RESOURCE_GROUP" --nsg-name "$NSG_NAME" --name Allow-HTTP --priority 1010 --direction Inbound --access Allow --protocol Tcp --source-address-prefixes Internet --source-port-ranges '*' --destination-port-ranges 80 >/dev/null
az network nsg rule create --resource-group "$RESOURCE_GROUP" --nsg-name "$NSG_NAME" --name Allow-HTTPS --priority 1020 --direction Inbound --access Allow --protocol Tcp --source-address-prefixes Internet --source-port-ranges '*' --destination-port-ranges 443 >/dev/null

az vm create \
  --resource-group "$RESOURCE_GROUP" \
  --name "$VM_NAME" \
  --location "$LOCATION" \
  --image Ubuntu2404 \
  --size Standard_B2s \
  --admin-username "$ADMIN_USERNAME" \
  --ssh-key-values "$SSH_PUBLIC_KEY" \
  --nsg "$NSG_NAME" \
  --nsg-rule NONE \
  --public-ip-sku Standard \
  --data-disk-sizes-gb 64 \
  --assign-identity \
  --custom-data infra/azure/cloud-init.yaml

VM_PRINCIPAL_ID=$(az vm show --resource-group "$RESOURCE_GROUP" --name "$VM_NAME" --query identity.principalId -o tsv)
ACR_ID=$(az acr show --resource-group "$RESOURCE_GROUP" --name "$ACR_NAME" --query id -o tsv)
az role assignment create --assignee-object-id "$VM_PRINCIPAL_ID" --assignee-principal-type ServicePrincipal --role AcrPull --scope "$ACR_ID" >/dev/null

VM_IP=$(az vm show -d --resource-group "$RESOURCE_GROUP" --name "$VM_NAME" --query publicIps -o tsv)
printf '\nAzure resources created.\nResource group: %s\nVM: %s\nACR: %s\nPublic IP: %s\n' "$RESOURCE_GROUP" "$VM_NAME" "$ACR_NAME" "$VM_IP"
printf 'Allow cloud-init to finish before connecting. Configure the private /etc/bpv/bpv.env file before first deploy.\n'
