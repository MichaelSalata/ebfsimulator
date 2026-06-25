
#!/usr/bin/env bash

gcloud builds submit \
  --verbosity=debug \
  --project=ebfsimulator-gcp \
  --region=us-central1 \
  --tag=gcr.io/ebfsimulator-gcp/test-image

gcloud run deploy ebf-dash-app-v0 \
  --image=gcr.io/ebfsimulator-gcp/test-image \
  --region=us-central1 \
  --project=ebfsimulator-gcp \
  --service-account=ebfsimulator-permissions@ebfsimulator-gcp.iam.gserviceaccount.com \
  --allow-unauthenticated

# TODO: GENERALIZE / AUTOMATE THESE 2 COMMANDS

# set -euo pipefail

# # Usage:
# #   bash DashApp/launch-cloud-run.sh [path-to-env-file]
# # Default env file:
# #   DashApp/example.env

# SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
# ENV_FILE="${1:-$SCRIPT_DIR/example.env}"

# if [[ ! -f "$ENV_FILE" ]]; then
#   echo "Env file not found: $ENV_FILE"
#   exit 1
# fi

# get_env_var() {
#   local key="$1"
#   local value
#   value=$(grep -E "^${key}=" "$ENV_FILE" | awk -F'=' '{print $2}' | tr -d ' "' || true)
#   echo "$value"
# }

# GCP_PROJECT_ID="$(get_env_var GCP_PROJECT_ID)"
# REGION="$(get_env_var REGION)"
# SERVICE_NAME="$(get_env_var SERVICE_NAME)"
# SERVICE_ACCOUNT="$(get_env_var SERVICE_ACCOUNT)"

# if [[ -z "$GCP_PROJECT_ID" || -z "$REGION" || -z "$SERVICE_NAME" ]]; then
#   echo "Missing required env vars in $ENV_FILE"
#   echo "Required: GCP_PROJECT_ID, REGION, SERVICE_NAME"
#   exit 1
# fi

# IMAGE="gcr.io/${GCP_PROJECT_ID}/${SERVICE_NAME}:latest"

# echo "Building image: $IMAGE"
# gcloud builds submit \
#   --project "$GCP_PROJECT_ID" \
#   --region "$REGION" \
#   --tag "$IMAGE"

# echo "Deploying Cloud Run service: $SERVICE_NAME"
# DEPLOY_ARGS=(
#   "$SERVICE_NAME"
#   --image "$IMAGE"
#   --region "$REGION"
#   --project "$GCP_PROJECT_ID"
#   --allow-unauthenticated
#   --port 8080
#   --memory 2Gi
#   --cpu 1
#   --timeout 600
#   --set-env-vars IS_PRODUCTION=True
# )

# if [[ -n "$SERVICE_ACCOUNT" ]]; then
#   DEPLOY_ARGS+=(--service-account "$SERVICE_ACCOUNT")
# fi

# gcloud run deploy "${DEPLOY_ARGS[@]}"

# echo "Deployment complete."