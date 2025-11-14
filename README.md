# VirusTotal Hash Checker

This script checks a file hash using the VirusTotal API v3.  
Requires a `.env` file containing:
```
VT_API_KEY=your_api_key_here
```

# Example
```bash
02_ARIT main*​​
02-arit ❯ uv run main.py --hash 44d88612fea8a8f36de82e1278abb02f

=== VirusTotal Result ===
Hash: 44d88612fea8a8f36de82e1278abb02f
Malicious: 65
Suspicious: 0
Undetected: 3
=========================

02_ARIT main*​​
02-arit ❯
```
