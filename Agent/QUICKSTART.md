# Quick Start Guide

Get started with AI Security Reviewer in 5 minutes!

## 🚀 Quick Start

### 1. Install Dependencies (2 minutes)

```bash
pip install -r requirements_python.txt
```

### 2. Run Your First Scan (1 minute)

```bash
python main.py scan data/sample_iac/insecure_sample.bicep
```

You should see findings like:
```
🔴 CRITICAL: 2
🟠 HIGH: 3
🟡 MEDIUM: 2
```

### 3. Generate a Report (1 minute)

```bash
python main.py scan data/sample_iac/insecure_sample.bicep -f markdown -o my-report.md
```

View the generated `my-report.md` file.

### 4. Scan Your Own Code (1 minute)

```bash
python main.py scan /path/to/your/infrastructure
```

## 🎯 Common Use Cases

### Security Gate in CI/CD

```bash
# Fail build if critical/high findings
python main.py scan ./infrastructure || exit 1
```

### Generate JSON for Integration

```bash
python main.py scan ./infra -f json -o results.json
```

### Scan Multiple Files

```bash
python main.py scan storage.bicep network.bicep compute.bicep
```

## 🤖 Enable AI Features (Optional)

1. **Get Azure OpenAI access**
2. **Run setup:**
   ```bash
   python main.py setup
   ```
3. **Scan with AI:**
   ```bash
   python main.py scan ./infra --use-ai
   ```

## 📚 Learn More

- [Full Setup Guide](SETUP.md)
- [README](README.md)
- [Sample Files](data/sample_iac/)

## 💡 Tips

- Start with `--help` to see all options
- Use sample files to understand the tool
- AI features are optional - basic analysis works without Azure
- Reports can be generated in JSON, Markdown, or plain text

## 🆘 Issues?

Check [SETUP.md](SETUP.md) troubleshooting section or open an issue.

---

Happy securing! 🛡️
