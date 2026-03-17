#!/usr/bin/env python3
import json
import csv
import sys
from pathlib import Path

def parse_jtl(jtl_file):
    """Parse JTL file and calculate metrics"""
    response_times = []
    errors = 0
    total = 0
    
    try:
        with open(jtl_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                total += 1
                elapsed = int(row.get('elapsed', 0))
                response_times.append(elapsed)
                if row.get('success', 'true') == 'false':
                    errors += 1
    except:
        return None
    
    if not response_times:
        return None
    
    response_times.sort()
    count = len(response_times)
    error_rate = (errors / total * 100) if total > 0 else 0
    mean_rt = sum(response_times) / count
    p90_rt = response_times[int(count * 0.9)]
    
    status = "FAIL" if error_rate > 1 or mean_rt > 2000 else "PASS"
    
    return {
        'total': total,
        'errors': errors,
        'error_rate': round(error_rate, 2),
        'mean_rt': round(mean_rt, 0),
        'p90_rt': round(p90_rt, 0),
        'status': status
    }

tests = [
    ('Baseline', 'baseline-results.jtl', 50),
    ('Load', 'load-results.jtl', 150),
    ('Peak', 'peak-results.jtl', 300),
    ('Stress', 'stress-results.jtl', 500)
]

results = []
overall_status = "PASS"

for phase, jtl_file, users in tests:
    if Path(jtl_file).exists():
        metrics = parse_jtl(jtl_file)
        if metrics:
            results.append({
                'phase': phase,
                'users': users,
                **metrics
            })
            if metrics['status'] == 'FAIL':
                overall_status = 'FAIL'

output = {
    'overall_status': overall_status,
    'tests': results
}

print(json.dumps(output))
