# Kubernetes Troubleshooting Guide

The following guide aims to describe the potential issues that may be encountered during the
deployment of FL services in K8S.

**NOTE: The guide was prepared based on the experience with the deployment on the local minikube cluster. Proposed
solutions
may not work in all cases, since K8S troubleshooting depends directly on specific cluster's configuration.**

## 1. Docker images troubleshooting

In order to build docker images for individual FL components, use the following commands:

* **FL Training Collector** (within _fl-training-collector_ directory)
    ```shell
  docker compose build -d
    ```

* **FL Repository** (within _fl-repository_ directory)
  ```shell
  docker compose build --build-arg DUMP=<DUMP-FLAG>
  ```
  Argument `<DUMP-FLAG>` is **optional** and indicates whether the database is to be initialized from the existing
  archive file. Possible values:
    - _dump_ - _db.dump_ file will be used to initialize database (remember, that to use this option, _db.dump_ file
      must be present within <nobr>_./fl-repository/mongo_db_</nobr>). In order to create a _db.dump_ file refer
      to <nobr>[FL Repository README](../fl-repository/README.md)</nobr>
    - _no_dump_ - initialize database from the scratch

Potential issues that can be encountered while building/running docker images:

### 1.1 Changes in Docker configuration are not included in re-build images

It may happen that the Docker will not register the changes in the configuration and will use cached steps. In order to
re-build Docker images without using the cache execute: <nobr>`docker compoe build --no-cache -d`</nobr>
or: <nobr>`docker compose up --build --force-recreate -d`</nobr>.

### 1.2 Docker container run freezes or throws an error: strconv.Atoi: parsing "": invalid syntax

It often happens when there are orphan container running for the projects. You may try the following commands (**NOTE:
These commands will stop and remove all the containers so use them carefully**): 
<nobr>`docker compose down --remove-orphans`</nobr> or: <nobr>`docker compose prune`</nobr>.

## 2. Helm installation troubleshooting

In order to deploy the helm charts use the following commands:

* **FL Training Collector** (within _fl-training-collector_ directory)
    ```shell
    helm install trainingcollector trainingcollector
    ```

* **FL Repository** (within _fl-repository_ directory)
  ```shell
  helm install flrepositorydb flrepositorydb
  ```

In order to verify the statuses of running pods use: `kubectl get pods`.
Example, output:

```text
NAME                                        READY   STATUS    RESTARTS    AGE
flrepositorydb-flrepository-cbdefd5l9ds     1/1     Running   0           2m15s
flrepositorydb-repositorydb-0               1/1     Running   0           2m17s
trainingcollector-trainingmain-eglefd762d   1/1     Running   0           1m30s
```

### 2.1 Status ImagePullBackOff or ErrImagePull

These errors often occur when the image specified for a given container cannot be pulled.
To troubleshoot these issues verify if:

1. _image.repository_ and _image.tag_ attribute from _value.yaml_ configuration correlate with the images that are
   present within the Docker registry (for local registry you may execute `docker ps` command to check on running
   images)
2. execute `kubectl logs <pod-name>` (e.g. <nobr>`kubectl logs flrepositorydb-repositorydb-0`</nobr>) to get more
   information about the error

## 3. Connection troubleshooting

When running FL service, it is crucial to make sure that they are able to communicate with each other. In order to
configure connection between FL services, modify the values in <nobr>`training-collector-config-map.yaml`</nobr>
and <nobr>`repository-config-map.yaml`</nobr>.

In <nobr>`training-collector-config-map.yaml`</nobr>:

* _FEDERATED_PORT_ - port of Flower server that is to be started (default: 8080)
* _REPOSITORY_ADDRESS_ - address to the flrepository, it should correspond to the DNS of running
  _flrepositorydb-flrepository_ service (default: "http://flrepositorydb-flrepository.cluster.local:9012")
* _CONTROLLER_ADDRESS_ - address to the FL controller (default: "http://fl-controller-app:5000")

In <nobr>`repository-config-map.yaml`</nobr>:

* _PORT_ - database port, it should correspond to the port passed in <nobr>`training-collector-config-map.yaml`</nobr>
  as part of _REPOSITORY_ADDRESS_

**NOTE: Before moving to the advanced troubleshooting, please make sure that the configmaps contain valid configuration!**

### 3.1 Error with removing temp.pkl file after starting the training in fltrainingcollector

Although it does not seem like a connection issue - it usually is. Sometimes, the logs do not catch and print the error
indicating that the connection with the database could not be established. To check the connection between K8S services,
refer to the point 3.2.

Another possibility is that there is no relevant data in the database. To solve this issue, refer to the introduction in
point 2. which describes the commands that can be used to populate database.

Finally, it is possible that there are restrictions in terms of the container's root filesystem (e.g. read-only).
They may be imposed by the security context configuration:

1. Check the _securityContext_ options in the _values.yaml_ (e.g. whether readOnlyRootFilesystem option is disabled or
   not).
2. You may also verify the security of the pod's container using the following commands (for a full guide refer
   to [K8S Security Context](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/)):
    3. `kubectl exec -it <fl-training-collector-pod-name> -- sh` (go to shell of the training collector container)
    4. `ls -l` or `cd .\code | ls -l` (list files and verify their permissions)

### 3.2 Issues with the communication between FL services (e.g. between Local Execution and Training Collector)

This issue may arise from different reasons. The first thing that should be verified is whether the addresses given in
the config maps are correct. For the FL Local Execution, the following values needs to be checked:

* _REPOSITORY_ADDRESS_ - should be the same as in <nobr>`training-collector-config-map.yaml`</nobr> (i.e.
  default: "http://flrepositorydb-flrepository.cluster.local:9012")
* _CONTROLLER_SVR_ADDRESS_ - should be the same as in <nobr>`training-collector-config-map.yaml`</nobr> (i.e.
  default: "http://fl-controller-app:5000")
* _FEDERATED_PORT_ - should be the same as in <nobr>`training-collector-config-map.yaml`</nobr> (i.e. default: 8080)
* _SERVER_ADDRESS_ - should correspond to the IP address of the remote service that runs FL Server (i.e. IP of training
  collector). It can be given using DNS (i.e. _trainingcollector-trainingmain_).

If the configmaps are configured correctly and the issues are still present, it is worth to verify the DNS setup (for
full debugging guide go
to [K8S DNS Debugging](https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/)):

1. Check DNS service addon: `kubectl get svc kube-dns -n kube-system`\
   Expected output:
    ```text
    NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)             AGE
    kube-dns     ClusterIP   10.0.0.10      <none>        53/UDP,53/TCP        1h
    ```
2. Check DNS endpoints: `kubectl get endpoints kube-dns -n kube-system`\
   Expected output:
   ```text
   NAME       ENDPOINTS                       AGE
    kube-dns   10.180.3.17:53,10.180.3.17:53    1h
   ```
3. Check if the CoreDNS is running: `kubectl -n kube-system -l k8s-app=kube-dns`\
   Expected output:
    ```text
    NAME                       READY     STATUS    RESTARTS   AGE
    coredns-7b96bf9f76-5hsxb   1/1       Running   0           1h
    coredns-7b96bf9f76-mvmmt   1/1       Running   0           1h
    ...
    ```
   If there are no CoreDNS records, it may need to be deployed manually. To do so, follow the instruction
   in [Core DNS Helm](https://github.com/coredns/helm).
4. Check the DNS configuration of FL services. Example on trainingcollector:
    5. `kubectl exec -it <trainingcollector-pod-name> -- /bin/bash` (go to bash of trainingcollector)
    6. `apt-get update` (download the system packages)
    7. `apt-get install dnsutils`
    8. `apt-get install curl`
    9. `apt-get install iputils-ping`
    10. `nslookup flrepositorydb-flrepository.cluster.local` (check the mapping to flrepositorydb)\
        Expected output:
         ```text
         Server:         10.96.0.10
         Address:        10.96.0.10#53
          
         Name:   flrepositorydb-flrepository.default.svc.cluster.local
         Address: 10.100.48.203
         ```
    11. `curl http://flrepositorydb-flrepository.cluster.local/model` (check communication with flrepositorydb)\
        Expected output (example):
        ```text
        [{"meta":{"library":"keras"},"model_name":"base","model_version":"base2","model_id":"62aae16f6ee3b61c9c6c2921"},{"model_name":"keras_test","model_version":"version_1","model_id":"6424597f48890c9dadfadecb","meta":{"library":"keras"}}]
        ```
    12. `ping <flrepository-pod-ip>` (check the connection between pods - to check pods IPs
        use `kubectl describe pods`)\
        Expected output:
        ```text
        PING 10.244.0.3 (10.244.0.3): 56 data bytes
        64 bytes from 10.244.0.3: icmp_seq=0 ttl=64 time=0.188 ms
        64 bytes from 10.244.0.3: icmp_seq=1 ttl=64 time=0.064 ms
        64 bytes from 10.244.0.3: icmp_seq=2 ttl=64 time=0.068 ms
        ```



