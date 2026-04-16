import subprocess
import sys
import platform

def run_cmd(cmd):
    """Run a shell command and print output."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        print(result.stdout)
        if result.stderr:
            print("Error:", result.stderr)
    except subprocess.TimeoutExpired:
        print("Command timed out.")
    except Exception as e:
        print("Error:", str(e))

def ping(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    cmd = f"ping {param} 4 {host}"
    print(f"\n--- PING {host} ---")
    run_cmd(cmd)

def traceroute(host):
    if platform.system().lower() == "windows":
        cmd = f"tracert {host}"
    else:
        cmd = f"traceroute {host}"
    print(f"\n--- TRACEROUTE {host} ---")
    run_cmd(cmd)

def nslookup(host):
    cmd = f"nslookup {host}"
    print(f"\n--- NSLOOKUP {host} ---")
    run_cmd(cmd)

def diagnose(host):
    print(f"\nDiagnosing {host}...")
    ping(host)
    traceroute(host)
    nslookup(host)

def main():
    if len(sys.argv) < 2:
        print("Usage: python nettool.py <host>")
        sys.exit(1)

    host = sys.argv[1]
    diagnose(host)

if __name__ == "__main__":
    main()