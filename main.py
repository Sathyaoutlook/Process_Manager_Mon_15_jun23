print('This is the Process Manager')

import psutil

def list_processes():
    print(f"{'PID':<10} {'Name':<25} {'Status':<10}")
    print("-" * 50)
    for proc in psutil.process_iter(['pid', 'name', 'status']):
        try:
            print(f"{proc.info['pid']:<10} {proc.info['name']:<25} {proc.info['status']:<10}")
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

def kill_process(pid):
    try:
        p = psutil.Process(pid)
        p.terminate()
        p.wait(timeout=3)
        print(f"Process {pid} terminated successfully.")
    except psutil.NoSuchProcess:
        print("No such process found.")
    except psutil.AccessDenied:
        print("Access denied. Try running as administrator.")
    except psutil.TimeoutExpired:
        print("Process did not terminate in time.")

if __name__ == "__main__":
    list_processes()
    try:
        pid_to_kill = int(input("\nEnter PID to kill: "))
        kill_process(pid_to_kill)
    except ValueError:
        print("Invalid PID entered.")
