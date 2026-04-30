import psutil

def get_process_list():
    process_list = []

    for p in psutil.process_iter(['pid', 'name', 'username', 'status', 'cpu_percent', 'memory_percent', 'num_threads']):
        try:
            info = p.info
            # Provide default values if some metrics are missing
            cpu = info.get('cpu_percent') or 0.0
            mem = info.get('memory_percent') or 0.0
            threads = info.get('num_threads') or 1
            status = info.get('status') or 'unknown'
            user = info.get('username') or 'N/A'
            
            process_list.append({
                "pid": info['pid'],
                "name": info['name'],
                "user": user,
                "status": status,
                "cpu_percent": round(cpu, 1),
                "memory_percent": round(mem, 2),
                "threads": threads
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    # Sort processes by CPU usage then Memory usage descending
    process_list.sort(key=lambda x: (x['cpu_percent'], x['memory_percent']), reverse=True)
    return process_list