[🇫🇷 Lire en Français](forensic-readiness-sop_fr.md) | 🇬🇧 English Version

# Digital Forensics Readiness SOP

## The Goal
When a security incident occurs, the SOC must contain the threat, but they must also preserve evidence for legal or HR proceedings. This SOP defines the Order of Volatility.

## The Order of Volatility
Evidence must be collected from the most volatile to the least volatile:
1. **CPU and Cache** (Lost in seconds).
2. **RAM (Memory)** (Lost on reboot). *Crucial for finding fileless malware.*
3. **Network Connections** (Lost on disconnect).
4. **Running Processes** (Lost on reboot).
5. **Disk Storage** (Persistent, but easily altered).
6. **Logs** (Backed up remotely, but can be deleted).

## The Golden Rule: Do Not Power Off
If a machine is compromised, do not pull the plug. This destroys the RAM. Instead, use EDR tools to isolate the machine from the network, but keep it powered on.

## Evidence Collection Procedure
1. Take a screenshot of the screen (shows the ransom note or active processes).
2. Use a tool like `winpmem` or `LiME` to dump the RAM to a secure USB.
3. Create a forensic image of the disk using `FTK Imager` or `dd`.
4. Document the Chain of Custody (Who touched it, when, where, and why).
