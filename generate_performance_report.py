import json
import csv
from pathlib import Path
from datetime import datetime

def parse_jtl(file_path):
    """Parse JTL file and calculate metrics"""
    response_times = []
    errors = 0
    total = 0
    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1
            elapsed = int(row.get('elapsed', 0))
            response_times.append(elapsed)
            if row.get('success', 'true') == 'false':
                errors += 1
    
    if not response_times:
        return None
    
    response_times.sort()
    count = len(response_times)
    
    return {
        'total_requests': total,
        'error_count': errors,
        'error_rate': (errors / total * 100) if total > 0 else 0,
        'mean_response_time': sum(response_times) / count,
        'median_response_time': response_times[count // 2],
        'min_response_time': min(response_times),
        'max_response_time': max(response_times),
        'p90_response_time': response_times[int(count * 0.9)],
        'p95_response_time': response_times[int(count * 0.95)],
        'p99_response_time': response_times[int(count * 0.99)]
    }

def load_statistics_json(file_path):
    """Load statistics.json from HTML report"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def generate_report():
    """Generate comprehensive performance report"""
    
    report_dir = Path('reports')
    
    # Test configurations
    tests = {
        'Baseline (50 users)': 'baseline',
        'Medium Load (150 users)': 'medium',
        'Peak Load (300 users)': 'peak',
        'Stress Test (500 users)': 'stress',
        'Endurance Test': 'endurance'
    }
    
    report = []
    report.append("=" * 80)
    report.append("PERFORMANCE TEST REPORT - DEMOBLAZE APPLICATION")
    report.append("=" * 80)
    report.append(f"\nReport Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("\n" + "=" * 80)
    report.append("EXECUTIVE SUMMARY")
    report.append("=" * 80)
    
    # Load baseline statistics if available
    baseline_stats_path = report_dir / 'baseline' / 'html' / 'statistics.json'
    if baseline_stats_path.exists():
        baseline_stats = load_statistics_json(baseline_stats_path)
        if baseline_stats and 'Total' in baseline_stats:
            total = baseline_stats['Total']
            report.append(f"\nBaseline Test (50 users):")
            report.append(f"  Total Requests: {int(total['sampleCount']):,}")
            report.append(f"  Error Rate: {total['errorPct']:.2f}%")
            report.append(f"  Mean Response Time: {total['meanResTime']:.0f} ms")
            report.append(f"  Median Response Time: {total['medianResTime']:.0f} ms")
            report.append(f"  90th Percentile: {total['pct1ResTime']:.0f} ms")
            report.append(f"  Throughput: {total['throughput']:.2f} req/sec")
    
    report.append("\n" + "=" * 80)
    report.append("DETAILED TEST RESULTS")
    report.append("=" * 80)
    
    # Analyze each test
    for test_name, test_folder in tests.items():
        report.append(f"\n{'-' * 80}")
        report.append(f"{test_name}")
        report.append(f"{'-' * 80}")
        
        # Try to load statistics.json first
        stats_path = report_dir / test_folder / 'html' / 'statistics.json'
        if stats_path.exists():
            stats = load_statistics_json(stats_path)
            if stats and 'Total' in stats:
                total = stats['Total']
                report.append(f"\nOverall Metrics:")
                report.append(f"  Total Requests: {int(total['sampleCount']):,}")
                report.append(f"  Successful Requests: {int(total['sampleCount'] - total['errorCount']):,}")
                report.append(f"  Failed Requests: {int(total['errorCount']):,}")
                report.append(f"  Error Rate: {total['errorPct']:.2f}%")
                report.append(f"\nResponse Times:")
                report.append(f"  Mean: {total['meanResTime']:.0f} ms")
                report.append(f"  Median: {total['medianResTime']:.0f} ms")
                report.append(f"  Min: {total['minResTime']:.0f} ms")
                report.append(f"  Max: {total['maxResTime']:.0f} ms")
                report.append(f"  90th Percentile: {total['pct1ResTime']:.0f} ms")
                report.append(f"  95th Percentile: {total['pct2ResTime']:.0f} ms")
                report.append(f"  99th Percentile: {total['pct3ResTime']:.0f} ms")
                report.append(f"\nThroughput:")
                report.append(f"  Requests/sec: {total['throughput']:.2f}")
                report.append(f"  Received KB/sec: {total['receivedKBytesPerSec']:.2f}")
                report.append(f"  Sent KB/sec: {total['sentKBytesPerSec']:.2f}")
                continue
        
        # Fallback to parsing JTL file
        jtl_path = report_dir / test_folder / 'results.jtl'
        if jtl_path.exists():
            metrics = parse_jtl(jtl_path)
            if metrics:
                report.append(f"\nOverall Metrics:")
                report.append(f"  Total Requests: {metrics['total_requests']:,}")
                report.append(f"  Failed Requests: {metrics['error_count']:,}")
                report.append(f"  Error Rate: {metrics['error_rate']:.2f}%")
                report.append(f"\nResponse Times:")
                report.append(f"  Mean: {metrics['mean_response_time']:.0f} ms")
                report.append(f"  Median: {metrics['median_response_time']:.0f} ms")
                report.append(f"  Min: {metrics['min_response_time']:.0f} ms")
                report.append(f"  Max: {metrics['max_response_time']:.0f} ms")
                report.append(f"  90th Percentile: {metrics['p90_response_time']:.0f} ms")
                report.append(f"  95th Percentile: {metrics['p95_response_time']:.0f} ms")
                report.append(f"  99th Percentile: {metrics['p99_response_time']:.0f} ms")
            else:
                report.append("\n  No data available")
        else:
            report.append("\n  Test not executed")
    
    # Performance Goals Analysis
    report.append("\n" + "=" * 80)
    report.append("PERFORMANCE GOALS ANALYSIS")
    report.append("=" * 80)
    
    if baseline_stats_path.exists():
        baseline_stats = load_statistics_json(baseline_stats_path)
        if baseline_stats and 'Total' in baseline_stats:
            total = baseline_stats['Total']
            
            report.append("\nGoal 1: Response Time < 2000ms for critical transactions")
            report.append(f"  Status: {'FAILED' if total['meanResTime'] > 2000 else 'PASSED'}")
            report.append(f"  Actual Mean: {total['meanResTime']:.0f} ms")
            
            report.append("\nGoal 2: Throughput > 500 requests/sec")
            report.append(f"  Status: {'FAILED' if total['throughput'] < 500 else 'PASSED'}")
            report.append(f"  Actual Throughput: {total['throughput']:.2f} req/sec")
            
            report.append("\nGoal 3: Error Rate < 1%")
            report.append(f"  Status: {'FAILED' if total['errorPct'] > 1 else 'PASSED'}")
            report.append(f"  Actual Error Rate: {total['errorPct']:.2f}%")
    
    # Key Findings
    report.append("\n" + "=" * 80)
    report.append("KEY FINDINGS & RECOMMENDATIONS")
    report.append("=" * 80)
    
    if baseline_stats_path.exists():
        baseline_stats = load_statistics_json(baseline_stats_path)
        if baseline_stats and 'Total' in baseline_stats:
            total = baseline_stats['Total']
            
            report.append("\nCritical Issues:")
            if total['errorPct'] > 1:
                report.append(f"  • High error rate ({total['errorPct']:.2f}%) exceeds acceptable threshold")
            if total['meanResTime'] > 2000:
                report.append(f"  • Mean response time ({total['meanResTime']:.0f}ms) exceeds 2-second target")
            if total['throughput'] < 500:
                report.append(f"  • Throughput ({total['throughput']:.2f} req/sec) below 500 req/sec target")
            
            report.append("\nRecommendations:")
            report.append("  • Investigate high error rates in transaction flows")
            report.append("  • Optimize database queries and API response times")
            report.append("  • Consider implementing caching strategies")
            report.append("  • Review server resource allocation (CPU, memory)")
            report.append("  • Implement connection pooling and optimize thread management")
    
    report.append("\n" + "=" * 80)
    report.append("END OF REPORT")
    report.append("=" * 80)
    
    # Write report to file
    report_text = '\n'.join(report)
    with open('PERFORMANCE_TEST_REPORT.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    print(report_text)
    print("\nReport saved to: PERFORMANCE_TEST_REPORT.txt")

if __name__ == '__main__':
    generate_report()
