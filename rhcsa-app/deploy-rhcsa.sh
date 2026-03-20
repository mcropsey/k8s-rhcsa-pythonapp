#!/bin/bash

# Configuration
IMAGE_NAME="rhcsa-tool"
TAG="v2"
TAR_FILE="rhcsa-tool_v2.tar"
BUILD_NODE="192.168.1.75"
OTHER_NODES=("192.168.1.76" "192.168.1.77" "192.168.1.78")
USER="mcropsey" # <--- Change this to your actual SSH username

echo "--- 1. Building OCI Image with Buildah ---"
sudo buildah bud -t ${IMAGE_NAME}:${TAG} .

echo "--- 2. Exporting Image to Tarball ---"
sudo buildah push ${IMAGE_NAME}:${TAG} docker-archive:${TAR_FILE}:${IMAGE_NAME}:${TAG}

echo "--- 3. Importing Image Locally (Node .75) ---"
sudo microk8s ctr -n k8s.io image import ${TAR_FILE}

echo "--- 4. Distributing to Other Nodes (.76 - .78) ---"
for NODE in "${OTHER_NODES[@]}"; do
    echo "Processing $NODE..."
    # Copy the tarball to the remote node
    scp ${TAR_FILE} ${USER}@${NODE}:/tmp/${TAR_FILE}
    
    # Import the image on the remote node and cleanup tmp
    ssh -t ${USER}@${NODE} "sudo microk8s ctr -n k8s.io image import /tmp/${TAR_FILE} && rm /tmp/${TAR_FILE}"
done

echo "--- 5. Updating and Applying Kubernetes Manifest ---"
# Set image name and ensure PullPolicy is Never
sed -i "s|image: .*|image: ${IMAGE_NAME}:${TAG}|g" rhcsa-combined.yaml
sed -i "s|imagePullPolicy: .*|imagePullPolicy: Never|g" rhcsa-combined.yaml

sudo microk8s kubectl apply -f rhcsa-combined.yaml

echo "--- 6. Cleanup Local Tarball ---"
rm ${TAR_FILE}

echo "Deployment complete across all nodes. Access via k8s.cropseyit.com"
