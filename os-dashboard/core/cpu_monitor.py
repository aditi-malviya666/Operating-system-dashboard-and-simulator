import psutil
import time

# History buffers
history_size = 50
cpu_history = []
memory_history = []
net_recv_history = []
net_sent_history = []
disk_read_history = []
disk_write_history = []

# For calculating delta rates
last_net = None
last_disk = None
last_time = None

def get_system_stats():
    global last_net, last_disk, last_time
    
    current_time = time.time()
    
    # CPU & Memory
    cpu = psutil.cpu_percent()
    cpu_cores = psutil.cpu_percent(percpu=True)
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    cpu_stats = psutil.cpu_stats()
    
    # Net & Disk
    net = psutil.net_io_counters()
    disk = psutil.disk_io_counters()
    
    # Rates computation
    if last_net is None:
        net_recv = 0
        net_sent = 0
        disk_read = 0
        disk_write = 0
    else:
        time_delta = current_time - last_time
        time_delta = time_delta if time_delta > 0 else 1
        
        net_recv = (net.bytes_recv - last_net.bytes_recv) / time_delta / 1024 # KB/s
        net_sent = (net.bytes_sent - last_net.bytes_sent) / time_delta / 1024 # KB/s
        disk_read = (disk.read_bytes - last_disk.read_bytes) / time_delta / 1024 # KB/s
        disk_write = (disk.write_bytes - last_disk.write_bytes) / time_delta / 1024 # KB/s
        
    last_net = net
    last_disk = disk
    last_time = current_time
    
    # Update histories
    _append_history(cpu_history, cpu)
    _append_history(memory_history, mem.percent)
    _append_history(net_recv_history, net_recv)
    _append_history(net_sent_history, net_sent)
    _append_history(disk_read_history, disk_read)
    _append_history(disk_write_history, disk_write)
    
    return {
        "cpu_percent": cpu,
        "cpu_cores": cpu_cores,
        "memory_percent": mem.percent,
        "memory_used": mem.used,
        "memory_total": mem.total,
        "swap_percent": swap.percent,
        "swap_used": swap.used,
        "swap_total": swap.total,
        "swap_sin": swap.sin,
        "swap_sout": swap.sout,
        "ctx_switches": cpu_stats.ctx_switches,
        "interrupts": cpu_stats.interrupts,
        "syscalls": getattr(cpu_stats, 'syscalls', 0), # Windows may not have this, defaults to 0
        "net_recv": net_recv,
        "net_sent": net_sent,
        "disk_read": disk_read,
        "disk_write": disk_write
    }

def _append_history(lst, val):
    lst.append(val)
    if len(lst) > history_size:
        lst.pop(0)

def get_histories():
    return {
        "cpu": cpu_history,
        "memory": memory_history,
        "net_recv": net_recv_history,
        "net_sent": net_sent_history,
        "disk_read": disk_read_history,
        "disk_write": disk_write_history
    }