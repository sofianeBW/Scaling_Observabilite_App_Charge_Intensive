#!/bin/bash
kubectl run busybox --image=busybox --rm -it --restart=Never -- \
  /bin/sh -c "while true; do wget -q -O- http://fastapi-svc.default.svc.cluster.local/cpu; done"