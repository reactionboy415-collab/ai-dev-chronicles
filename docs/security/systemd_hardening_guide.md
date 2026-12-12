### Essential Systemd Security Directives
Apply these settings within the `[Service]` block of your unit file:

- `ProtectSystem=strict`: Mounts `/usr`, `/boot`, and `/etc` as read-only.
- `ProtectHome=true`: Makes home directories inaccessible to the service.
- `PrivateTmp=true`: Provides a private `/tmp` namespace separate from the host.
- `NoNewPrivileges=true`: Prevents the service and its children from elevating privileges.
- `RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6`: Limits network socket types.
- `CapabilityBoundingSet=`: Removes all kernel capabilities unless explicitly listed.
- `DevicePolicy=closed`: Restricts access to physical device nodes.
