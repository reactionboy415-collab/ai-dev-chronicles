### Recommended Hardening Directives
Applying these flags to your `[Service]` block significantly reduces the blast radius of a compromised process:

```ini
ProtectSystem=full
ProtectHome=true
PrivateTmp=true
NoNewPrivileges=true
RestrictRealtime=true
CapabilityBoundingSet=
DevicePolicy=closed
MemoryDenyWriteExecute=true
LockPersonality=true
```
