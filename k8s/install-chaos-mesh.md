# Install Chaos Mesh (quick start)

This guide assumes a local cluster (kind or minikube) and `helm`.

## 1) Add repo
```bash
helm repo add chaos-mesh https://charts.chaos-mesh.org
helm repo update
```

## 2) Install
```bash
kubectl create ns chaos-mesh
helm install chaos-mesh chaos-mesh/chaos-mesh -n chaos-mesh \
  --set dashboard.create=true \
  --set dashboard.service.type=ClusterIP
```

## 3) Access dashboard (optional)
```bash
kubectl -n chaos-mesh port-forward svc/chaos-dashboard 2333:2333
```
Open: http://localhost:2333
