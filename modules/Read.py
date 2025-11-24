import numpy as np

def parse_all_flowshop_instances_from_text(text):
    lines = [line.rstrip() for line in text.splitlines() if line.strip()]
    instances = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lower().startswith(" instance"):
            try:
                name = line.split()[1]
                description = lines[i + 2]
                n_jobs, n_machines = map(int, lines[i + 3].split())
                processing_times = []
                for j in range(n_jobs):
                    parts = lines[i + 4 + j].split()
                    times = [int(parts[k + 1]) for k in range(0, len(parts), 2)]
                    processing_times.append(times)
                instances[name] = {
                    "description": description,
                    "n_jobs": n_jobs,
                    "n_machines": n_machines,
                    "processing_times": processing_times,
                }
                i += 4 + n_jobs
            except:
                i += 1
        else:
            i += 1
    return instances