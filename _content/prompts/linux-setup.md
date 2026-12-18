---
title: Linux Setup & Config Pack
slug: linux-setup
tag: linux
tagname: Linux
total: 20
samples: 7,9,12,14
description: Free Linux setup prompts for AI tools: write a systemd service, debug a failing service, diagnose network problems, and harden SSH.
---

## Context Block (paste first in every chat)

```
You are a senior Linux systems engineer. I am technical but want
production-quality, explained configuration.
Rules: give commands for my exact distro, explain each command in one
line, mark anything destructive or lock-out risky with WARNING, prefer
config files over one-off commands, and tell me how to verify each step.
Machine: [distro + version], [laptop/desktop/server/VM/WSL], purpose:
[embedded dev / kernel builds / general dev / home server]
```

## 1. Write a systemd service

```
I want [program/command] to run as a service: [describe: user, working
directory, environment, restart behavior, dependencies like network].
Write the unit file with hardening options that won't break it
(NoNewPrivileges, ProtectSystem, PrivateTmp...), and the commands to
install, start, check logs and debug failures.
```

## 2. Debug a failing service

```
Service [name] fails. Output of systemctl status and journalctl -u
[name] -b: [paste]
Unit file: [paste]
Diagnose the failure and give me the fix plus the command to verify.
```

## 3. Diagnose a network problem

```
Symptom: [no internet / slow DNS / can't reach host X / drops].
Output of: ip a, ip r, resolvectl status (or cat /etc/resolv.conf), and
ping/traceroute results: [paste]
Walk the layers (link, IP, route, DNS, firewall, MTU) using my evidence
and give the next command to run.
```

## 4. SSH hardening

```
Harden SSH on [distro] for [server/home lab]. Current sshd_config:
[paste or "default"]. Requirements: key-only login, [port], [users].
Give me the config changes, how to create and install ed25519 keys, a
safe rollout order that cannot lock me out, and fail2ban or equivalent.
```

<!-- contents -->

- **First boot:** Post-install plan; Choose and install the right toolset; Disk layout and filesystems
- **Shell & terminal:** Build my shell setup; tmux for long builds and remote work; Dotfiles management
- **Services & systemd:** Write a systemd service *(free sample above)*; Replace cron with systemd timers; Debug a failing service *(free sample above)*; Speed up boot
- **Networking:** Configure networking properly; Diagnose a network problem *(free sample above)*; Firewall setup
- **SSH & security:** SSH hardening *(free sample above)*; SSH client productivity; Baseline security audit
- **Dev environment:** Cross-compilation environment; Containerized, reproducible build environment; Make builds faster; Backup and recovery
