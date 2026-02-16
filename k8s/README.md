# Kubernetes Lab (v3)

This folder provides a Kubernetes deployment of the same lab and a direct mapping to **Chaos Mesh**.

## Quick start with kind
1) Create a cluster
```bash
kind create cluster --name chaos-lab
```

2) Build local images and load into kind
```bash
docker build -t chaos/orders-api:local ./services/orders-api
docker build -t chaos/inventory-api:local ./services/inventory-api
kind load docker-image chaos/orders-api:local --name chaos-lab
kind load docker-image chaos/inventory-api:local --name chaos-lab
```

3) Deploy the lab
```bash
kubectl apply -f k8s/00-namespace.yaml
kubectl apply -f k8s/01-orders-api.yaml
kubectl apply -f k8s/02-inventory-api.yaml
kubectl apply -f k8s/03-loadgen-k6.yaml
```

4) Install Chaos Mesh
Follow `k8s/install-chaos-mesh.md`

5) Run a chaos experiment (Chaos Mesh)
```bash
kubectl apply -f k8s/chaos-mesh/10-stress-cpu.yaml
```

6) Cleanup
```bash
kubectl delete ns chaos-lab
kind delete cluster --name chaos-lab
```
