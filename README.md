# Cloud DevOps Labs

**Author:** Dr. Alwahab Dhulfiqar Zoltan

Practical laptop labs by Dr. Alwahab Dhulfiqar Zoltan for university IT and cloud computing students. Use a disposable Linux environment. No cloud subscription is required for the first six labs.

## Start the Linux practical lab

1. **[Download the student lab ZIP](https://github.com/DhulfiqarZoltan/cloud-devops-labs/raw/refs/heads/main/linux-permissions-lab.zip)**.
2. Extract it into your **Linux home directory**, giving you `~/linux-permissions-lab/app.py`.
3. Follow the [setup and command-by-command guide](01-linux/README.md). Try the exercise before opening [its solution](01-linux/SOLUTION.md).

The ZIP contains the runnable application, full instructions, a separate exercise solution, and the author/license notice. Use Ubuntu 24.04 in a disposable VM or WSL2, with Python 3, curl, and your own sudo account. The permissions practical video and Short are available on the channel.

| Episode | Lab | Status |
|---|---|---|
| 1 | [Linux: Users, Permissions, and Processes](01-linux/README.md) | Full practical lab verified; video and Short available |
| Bonus | [Linux Networking: Fix Connection Refused](linux-networking/README.md) | English and Hungarian labs and Shorts publicly available |
| 2 | [Docker: First Containerized Web App](02-docker/README.md) | Planned |
| 3 | [Podman: Rootless Containers](03-podman/README.md) | Planned |
| 4 | [CI/CD with GitHub Actions](04-github-actions/README.md) | Planned |
| 5 | [Kubernetes with Minikube](05-minikube/README.md) | Planned |
| 6 | [Kubernetes Troubleshooting](06-kubernetes-troubleshooting/README.md) | Planned |

Each completed episode folder contains setup instructions, runnable source, an expected error and fix, and an independent exercise. The same small Python web app connects the lessons. Later lab folders are placeholders until their demos pass verification.

Original lab code and prose: MIT license, see LICENSE. No credentials, personal student information, or paid resources belong in this repository.

## Linux networking materials

[Download networking ZIP](https://github.com/DhulfiqarZoltan/cloud-devops-labs/raw/refs/heads/main/linux-networking-lab.zip) · [Step-by-step networking guide](linux-networking/README.md) · [Exercise solution](linux-networking/SOLUTION.md). Extract into your Linux home directory as `~/linux-networking-lab`.


## Linux processes: Find and Stop the Right Process

Author: Dr. Alwahab Dhulfiqar Zoltan

[Download process lab ZIP](https://github.com/DhulfiqarZoltan/cloud-devops-labs/raw/refs/heads/main/linux-processes-lab.zip) · [Complete process guide](linux-processes/README.md) · [Exercise solution](linux-processes/SOLUTION.md). Extract as `~/linux-processes-lab` inside Linux.

New English and Hungarian tutorial packages cover `Address already in use`, matching a PID to its listening port, owner/command verification, targeted TERM, restart and cleanup. The clean Ubuntu demo and separate port-8080 exercise pass. English and Hungarian videos are publicly available.


## Linux disk space: df and du

Author: Dr. Alwahab Dhulfiqar Zoltan

[Download disk-space ZIP](https://github.com/DhulfiqarZoltan/cloud-devops-labs/raw/refs/heads/main/linux-disk-space-lab.zip) · [Step-by-step guide](linux-disk-space/README.md) · [Exercise solution](linux-disk-space/SOLUTION.md).

A verified Ubuntu lab covering filesystem capacity, folder usage, hidden data, an intentional wrong-path error, inode checks and guarded cleanup. Extract as `~/linux-disk-space-lab`. Only 36 MiB of disposable data is created (48 MiB for the exercise); no filesystem is filled. English and Hungarian tutorial editions share these materials.


## Linux application logs: diagnose a failing feature

Author: Dr. Alwahab Dhulfiqar Zoltan

[Download lab ZIP](linux-app-logs-lab.zip) · [English guide](linux-app-logs/README.md) · [Magyar útmutató](linux-app-logs/README.hu.md) · [Exercise solution](linux-app-logs/SOLUTION.md). A local Python web app, real HTTP 500, grep and tail diagnosis, targeted configuration fix and independent exercise. Video editions are in production.
