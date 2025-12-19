# Infrastructure Deployment

This folder contains infrastructure deployment code that references AVM modules.

## Environments

### Development (`dev/`)
- Contains **intentional security issues** for testing the Agent
- Used to demonstrate how the Agent detects misconfigurations
- Not for actual deployment

### Production (`production/`)
- Contains **secure configurations** following best practices
- Demonstrates proper usage of AVM modules
- Production-ready security settings

## Testing with the Agent

### Scan Development Environment (should find issues)
```bash
cd ../Agent
python main.py scan "../Infrastructure Deployment/dev" --use-ai -f markdown -o dev-security-report.md
```

### Scan Production Environment (should be clean)
```bash
cd ../Agent
python main.py scan "../Infrastructure Deployment/production" --use-ai -f markdown -o prod-security-report.md
```

### Compare Both Environments
```bash
cd ../Agent
python main.py scan "../Infrastructure Deployment" --use-ai -f markdown -o full-security-report.md
```

## Expected Results

**Development Environment:**
- ❌ Storage Account: HTTP traffic allowed
- ❌ Storage Account: TLS 1.0 (outdated)
- ❌ Storage Account: Public network access enabled
- ❌ Key Vault: Soft delete disabled
- ❌ Key Vault: Purge protection disabled
- ❌ Virtual Machine: Default admin username
- ❌ Virtual Machine: Password authentication enabled

**Production Environment:**
- ✅ All security controls properly configured
- ✅ HTTPS-only traffic
- ✅ TLS 1.2+
- ✅ Private endpoints
- ✅ Soft delete and purge protection enabled
