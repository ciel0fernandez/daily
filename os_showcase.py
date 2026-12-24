#!/usr/bin/env python3
"""
OS Class Live Showcase: Advanced Linux Utilities & Kernel Concepts
Platform: Ubuntu on WSL2 / Linux
"""

import os
import sys
import time
import shutil
import subprocess

GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

def banner():
    os.system("clear" if os.name == "posix" else "cls")
    print(f"{CYAN}{BOLD}==============================================================={RESET}")
    print(f"{GREEN}{BOLD}    OS CONCEPTS LIVE LAB: 10 POWERFUL LINUX TOOLS IN ACTION    {RESET}")
    print(f"{YELLOW}    Running natively under: Ubuntu on Windows WSL2 Kernel       {RESET}")
    print(f"{CYAN}{BOLD}==============================================================={RESET}\n")

def run_bash_cmd(cmd_desc, bash_command):
    print(f"\n{BOLD}▶ {cmd_desc}{RESET}")
    print(f"{YELLOW}Command:{RESET} {CYAN}{bash_command}{RESET}\n")
    time.sleep(1)
    subprocess.run(["bash", "-c", bash_command])
    print(f"\n{GREEN}✔ Demo completed.{RESET}")
    input(f"{YELLOW}Press Enter to return to menu...{RESET}")

def demo_pv():
    # Demonstrates Pipe buffering and real-time I/O throughput rate
    run_bash_cmd(
        "pv (Pipe Viewer) - Visualizing IPC throughput without blocking pipeline",
        "head -c 100M /dev/urandom | pv -cN 'Random_Stream' -L 20M > /dev/null"
    )

def demo_sponge():
    # Demonstrates race condition prevention when truncating a file while reading it
    setup = "echo -e 'zebra\\napple\\nbanana\\norange' > fruits.txt"
    demo_cmd = (
        f"{setup} && cat fruits.txt && "
        "echo -e '\\n--- Sorting with sponge (no file truncation race condition) ---' && "
        "cat fruits.txt | sort | sponge fruits.txt && cat fruits.txt && rm fruits.txt"
    )
    run_bash_cmd(
        "sponge (moreutils) - Absorbing input stream before in-place overwriting",
        demo_cmd
    )

def demo_socat():
    # Demonstrates bidirectional IPC stream relaying (TCP echo server in 1 line)
    server_cmd = (
        "echo 'Spinning up quick socat echo daemon on port 9999...' && "
        "socat -v TCP-LISTEN:9999,fork,reuseaddr EXEC:'/bin/cat' & PID=$! ; sleep 1 ; "
        "echo 'Hello OS Class!' | socat - TCP:127.0.0.1:9999 ; kill $PID 2>/dev/null"
    )
    run_bash_cmd(
        "socat - Multipurpose socket relayer (connecting byte streams across networks)",
        server_cmd
    )

def demo_ncdu():
    # Demonstrates file traversal and disk block usage via VFS (Curses TUI)
    run_bash_cmd(
        "ncdu - Fast disk usage visualization based on stat() and block sizes",
        "ncdu /tmp"
    )

def demo_entr():
    # Demonstrates kernel event-driven I/O using inotify instead of polling
    demo_cmd = (
        "touch /tmp/test_watch.txt && "
        "(sleep 2 && echo 'print(\"Triggered by inotify event!\")' >> /tmp/test_watch.txt &) && "
        "echo /tmp/test_watch.txt | entr -p -d python3 -c 'print(\"--> Kernel noticed file modification!\")'"
    )
    run_bash_cmd(
        "entr - Event-driven execution hooked into Linux inotify subsystem",
        demo_cmd
    )

def demo_fzf():
    # Demonstrates fuzzy interactive stream search directly accessing /dev/tty
    demo_cmd = (
        "seq 1 1000 | awk '{print \"Kernel_Process_Candidate_\" $1}' | "
        "fzf --height 40% --border --prompt='Select Process > ' || true"
    )
    run_bash_cmd(
        "fzf - Fuzzy search over stdin pipelines using terminal direct I/O",
        demo_cmd
    )

def demo_shuf():
    # Demonstrates PRNG reservoir sampling directly inside coreutils
    demo_cmd = (
        "echo -e 'Deadlock\\nStarvation\\nPaging\\nThrashing\\nInterrupt' | "
        "shuf -n 3 --random-source=/dev/urandom"
    )
    run_bash_cmd(
        "shuf - Hardware random reservoir sampling for process/data shuffling",
        demo_cmd
    )

def demo_lsof():
    # Demonstrates process open file descriptors tracked in kernel (/proc/$PID/fd)
    run_bash_cmd(
        "lsof - Inspecting open File Descriptors (Sockets, Inodes, Pipes) of current shell",
        "lsof -p $$ | head -n 20"
    )

def demo_perf():
    # Demonstrates CPU PMU counters via perf_event_open() syscall
    run_bash_cmd(
        "perf - Hardware performance profiling (IPC, cache misses, branch misses)",
        "perf stat -e cycles,instructions,cache-misses,branch-misses sleep 1 2>&1"
    )

def demo_bpftrace():
    # Demonstrates eBPF kernel tracing inside the Linux kernel
    bpf_script = "bpftrace -e 'tracepoint:syscalls:sys_enter_openat { @[comm] = count(); } interval:s:2 { exit(); }' 2>&1"
    run_bash_cmd(
        "bpftrace - In-kernel bytecode execution tracking openat() syscalls per process",
        f"if [ $(id -u) -ne 0 ]; then sudo {bpf_script}; else {bpf_script}; fi"
    )

MENU = {
    "1": ("pv (Pipe Viewer)", demo_pv),
    "2": ("sponge (Race-free in-place pipe)", demo_sponge),
    "3": ("socat (Bidirectional streams)", demo_socat),
    "4": ("ncdu (Interactive disk usage)", demo_ncdu),
    "5": ("entr (Kernel inotify watcher)", demo_entr),
    "6": ("fzf (Terminal fuzzy finder)", demo_fzf),
    "7": ("shuf (Reservoir sampling)", demo_shuf),
    "8": ("lsof (Kernel file descriptors)", demo_lsof),
    "9": ("perf (Hardware Performance Counters)", demo_perf),
    "10": ("bpftrace (eBPF Kernel Probing)", demo_bpftrace),
}

def check_env():
    # Verify WSL and dependencies
    is_wsl = "microsoft" in open("/proc/version", "r").read().lower() if os.path.exists("/proc/version") else False
    print(f"[*] Platform Check: {'Linux on WSL2 (Verified)' if is_wsl else 'Native Linux'}")
    
    missing = []
    tools = ["pv", "sponge", "socat", "ncdu", "entr", "fzf", "shuf", "lsof"]
    for t in tools:
        if not shutil.which(t):
            missing.append(t)
    if missing:
        print(f"{YELLOW}[!] Notice: Some tools are not installed yet: {', '.join(missing)}{RESET}")
        print(f"{CYAN}Install with: sudo apt update && sudo apt install -y pv moreutils socat ncdu entr fzf lsof linux-tools-generic bpftrace{RESET}\n")
    time.sleep(1.5)

def main():
    check_env()
    while True:
        banner()
        for key, (name, _) in MENU.items():
            print(f" {CYAN}{key.rjust(2)}.{RESET} {name}")
        print(f"  {RED}0.{RESET} Exit")
        
        choice = input(f"\n{BOLD}Select an OS command to demonstrate [0-10]: {RESET}").strip()
        if choice == "0":
            print(f"{GREEN}Session finished.{RESET}")
            sys.exit(0)
        elif choice in MENU:
            try:
                MENU[choice][1]()
            except Exception as e:
                print(f"{RED}Execution failed: {e}{RESET}")
                input("Press Enter to continue...")
        else:
            print(f"{RED}Invalid option!{RESET}")
            time.sleep(0.8)

if __name__ == "__main__":
    main()
