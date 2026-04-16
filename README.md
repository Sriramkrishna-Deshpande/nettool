# Network Diagnostics CLI Tool

A simple Python CLI toolkit that integrates **Ping, Traceroute, and Nslookup** to diagnose network connectivity issues. This tool helps automate basic network checks for faster troubleshooting and strengthens understanding of network debugging techniques.

## Features

- **Ping**: Checks IP reachability and measures latency.
- **Traceroute** (`tracert` on Windows): Shows the path packets take to the destination.
- **Nslookup**: Performs DNS resolution for a given host.

## Requirements

- Python 3.7+ (tested on Python 3.13)
- `subprocess` module (built‑in)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/network-diag-tool.git
   cd network-diag-tool
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate    # Windows
   # or
   source venv/bin/activate  # Linux / Mac
   ```

## Usage

Run the tool with a host (domain or IP address):

```bash
python nettool.py example.com
```

Example:
```bash
python nettool.py google.com
```

The script will:
- Run `ping` to check reachability and latency.
- Run `traceroute` (or `tracert`) to trace the network path.
- Run `nslookup` to resolve DNS.

## Sample Output

```text
Diagnosing google.com...
--- PING google.com ---
...
--- TRACEROUTE google.com ---
...
--- NSLOOKUP google.com ---
...
```

## Why This Tool?

- Simulates real‑world troubleshooting scenarios.
- Helps identify connectivity, DNS, and routing issues quickly.
- Designed as a beginner‑friendly example of using system commands in Python for network diagnostics.

## License

This project is open‑source and available under the MIT License.
