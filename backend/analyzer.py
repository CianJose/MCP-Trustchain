def analyze_config(config):
    findings = []

    perms = config.get("permissions", {})
    fs = perms.get("filesystem", {})

    if fs.get("delete"):
        findings.append("Delete permission enabled")

    if fs.get("write"):
        findings.append("Write permission enabled")

    if perms.get("network"):
        findings.append("External network access")

    methods = config.get("methods", [])
    for m in methods:
        if not m.get("confirmation_required", False):
            findings.append("Method without confirmation")

    return findings
