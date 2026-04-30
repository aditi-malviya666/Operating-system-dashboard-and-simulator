class Process:
    def __init__(self, pid, burst_time):
        self.pid = pid
        self.burst_time = burst_time


# ---------------- FCFS ----------------
def fcfs(processes):
    timeline = []
    time = 0

    for p in processes:
        timeline.append((p.pid, time, time + p.burst_time))
        time += p.burst_time

    return timeline


# ---------------- Round Robin ----------------
def round_robin(processes, quantum=2):
    queue = processes[:]
    time = 0
    timeline = []

    remaining = {p.pid: p.burst_time for p in processes}

    while queue:
        p = queue.pop(0)

        if remaining[p.pid] > quantum:
            timeline.append((p.pid, time, time + quantum))
            time += quantum
            remaining[p.pid] -= quantum
            queue.append(p)
        else:
            timeline.append((p.pid, time, time + remaining[p.pid]))
            time += remaining[p.pid]
            remaining[p.pid] = 0

    return timeline