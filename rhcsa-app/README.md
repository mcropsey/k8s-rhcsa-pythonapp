Here is the complete summary of the manual steps and commands used to build, distribute, and deploy your updated **v2** application across the four-node cluster (**192.168.1.75–.78**).

---

## 🛠️ Phase 1: Image Preparation (rk1 / .75)
To update the application, the modified `app.py` and local assets had to be packaged into a new container image using the `Dockerfile`.

1.  **Build the Image:** Used `buildah` to create the `v2` version of the tool.
    ```bash
    sudo buildah bud -t rhcsa-tool:v2 .
    ```
2.  **Export to Tarball:** Converted the OCI image into a portable file. Note: If the command is run multiple times, `buildah` requires the existing file to be manually handled, as it does not support modifying existing archives.
    ```bash
    sudo buildah push rhcsa-tool:v2 docker-archive:rhcsa-tool_v2.tar:rhcsa-tool:v2
    ```

---

## 📦 Phase 2: Manual Distribution & Import (All Nodes)
Since there is no central image registry, the `rhcsa-tool_v2.tar` file was placed on all four systems to be loaded into the local container runtimes.

1.  **File Sync:** The `rhcsa-tool_v2.tar` was copied to the local directory of **rk1, rk2, rk3, and rk4**.
2.  **Import to Kubernetes Namespace:** The image was imported into the `k8s.io` namespace. This is the specific namespace where MicroK8s looks for images to run pods.
    ```bash
    sudo microk8s ctr --namespace k8s.io images import rhcsa-tool_v2.tar
    ```
    *Note: The `--namespace` flag was used to avoid "two forms of the same flag" errors common with the `-n` shortcut in certain `ctr` versions.*
3.  **Verify Local Images:** Confirmed the image is present and visible to the runtime.
    ```bash
    sudo microk8s ctr --namespace k8s.io images list | grep rhcsa-tool
    ```

---

## 🚀 Phase 3: Kubernetes Deployment (rk1)
With the updated image staged on every node, the final step was updating the cluster configuration.

1.  **Apply Updated Manifest:** Executed the `kubectl apply` command for the `rhcsa-combined.yaml`.
    ```bash
    sudo microk8s kubectl apply -f rhcsa-combined.yaml
    ```
2.  **Manifest Logic:**
    * **DaemonSet:** Deployed one pod to each node in the cluster.
    * **ImagePullPolicy (Never):** Explicitly set to `Never` to ensure nodes used the local `v2` tarball rather than attempting to pull from an external registry.
    * **Port Mapping:** Internal container port **5000** was mapped to **NodePort 30080**.

---

## 📊 Phase 4: Cluster Verification
These commands were used to confirm the 4-node deployment was successful and healthy.

* **Pod Status:** Verified that all 4 pods transitioned to `Running` status across the unique node IPs.
    ```bash
    kubectl get pods -o wide
    ```
* **Service Check:** Confirmed the `rhcsa-service` is correctly routing traffic.
    ```bash
    kubectl describe service rhcsa-service
    ```
* **Log Verification:** Checked that the Python app correctly identified the hostname of each node upon startup.
    ```bash
    kubectl logs -l app=rhcsa
    ```

**Would you like me to create a simple Markdown file (`SUMMARY.md`) on your primary node containing these exact steps for future reference?**