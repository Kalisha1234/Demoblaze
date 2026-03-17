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

def generate_html_report():
    """Generate comprehensive HTML performance report"""
    
    report_dir = Path('reports')
    
    # Test configurations
    tests = {
        'Baseline (50 users)': 'baseline',
        'Medium Load (150 users)': 'medium',
        'Peak Load (300 users)': 'peak',
        'Stress Test (500 users)': 'stress',
        'Endurance Test': 'endurance'
    }
    
    html = []
    
    # HTML Header with CSS
    html.append('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Performance Test Report - DemoBlaze</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-radius: 8px;
        }
        
        h1 {
            color: #2c3e50;
            border-bottom: 4px solid #3498db;
            padding-bottom: 15px;
            margin-bottom: 30px;
            font-size: 2.5em;
        }
        
        h2 {
            color: #2c3e50;
            margin-top: 40px;
            margin-bottom: 20px;
            padding: 10px;
            background: #ecf0f1;
            border-left: 5px solid #3498db;
            font-size: 1.8em;
        }
        
        h3 {
            color: #34495e;
            margin-top: 30px;
            margin-bottom: 15px;
            font-size: 1.4em;
            border-bottom: 2px solid #bdc3c7;
            padding-bottom: 8px;
        }
        
        .metadata {
            background: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 30px;
            font-size: 0.95em;
        }
        
        .summary-box {
            background: #3498db;
            color: white;
            padding: 25px;
            border-radius: 8px;
            margin: 20px 0;
        }
        
        .summary-box h3 {
            color: white;
            border: none;
            margin-top: 0;
        }
        
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }
        
        .metric-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #3498db;
        }
        
        .metric-card h4 {
            color: #2c3e50;
            margin-bottom: 10px;
            font-size: 1.1em;
        }
        
        .metric-value {
            font-size: 1.8em;
            font-weight: bold;
            color: #3498db;
        }
        
        .metric-label {
            color: #7f8c8d;
            font-size: 0.9em;
            margin-top: 5px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            background: white;
        }
        
        th {
            background: #34495e;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: 600;
        }
        
        td {
            padding: 12px;
            border-bottom: 1px solid #ecf0f1;
        }
        
        tr:hover {
            background: #f8f9fa;
        }
        
        .status-passed {
            color: #27ae60;
            font-weight: bold;
        }
        
        .status-failed {
            color: #e74c3c;
            font-weight: bold;
        }
        
        .error-high {
            color: #e74c3c;
            font-weight: bold;
        }
        
        .error-medium {
            color: #f39c12;
            font-weight: bold;
        }
        
        .error-low {
            color: #27ae60;
            font-weight: bold;
        }
        
        .test-section {
            background: #fff;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 25px;
            margin: 20px 0;
        }
        
        .recommendations {
            background: #fff3cd;
            border-left: 5px solid #ffc107;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
        }
        
        .recommendations ul {
            margin-left: 20px;
            margin-top: 10px;
        }
        
        .recommendations li {
            margin: 8px 0;
        }
        
        .critical-issues {
            background: #f8d7da;
            border-left: 5px solid #dc3545;
            padding: 20px;
            margin: 20px 0;
            border-radius: 5px;
        }
        
        .critical-issues ul {
            margin-left: 20px;
            margin-top: 10px;
        }
        
        .critical-issues li {
            margin: 8px 0;
            color: #721c24;
        }
        
        .goal-table {
            margin: 20px 0;
        }
        
        .goal-table td:first-child {
            font-weight: 600;
        }
        
        @media print {
            body {
                background: white;
                padding: 0;
            }
            
            .container {
                box-shadow: none;
                padding: 20px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Performance Test Report - DemoBlaze Application</h1>
        
        <div class="metadata">
            <strong>Report Generated:</strong> ''' + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + '''<br>
            <strong>Test Application:</strong> DemoBlaze (Swag Labs)<br>
            <strong>Test Tool:</strong> Apache JMeter
        </div>
''')
    
    # Executive Summary
    baseline_stats_path = report_dir / 'baseline' / 'html' / 'statistics.json'
    if baseline_stats_path.exists():
        baseline_stats = load_statistics_json(baseline_stats_path)
        if baseline_stats and 'Total' in baseline_stats:
            total = baseline_stats['Total']
            
            html.append('''
        <h2>Executive Summary</h2>
        <div class="summary-box">
            <h3>Baseline Test (50 users)</h3>
            <div class="metrics-grid">
                <div class="metric-card">
                    <h4>Total Requests</h4>
                    <div class="metric-value">''' + f"{int(total['sampleCount']):,}" + '''</div>
                </div>
                <div class="metric-card">
                    <h4>Error Rate</h4>
                    <div class="metric-value">''' + f"{total['errorPct']:.2f}%" + '''</div>
                </div>
                <div class="metric-card">
                    <h4>Mean Response Time</h4>
                    <div class="metric-value">''' + f"{total['meanResTime']:.0f} ms" + '''</div>
                </div>
                <div class="metric-card">
                    <h4>Throughput</h4>
                    <div class="metric-value">''' + f"{total['throughput']:.2f}" + '''</div>
                    <div class="metric-label">requests/sec</div>
                </div>
            </div>
        </div>
''')
    
    # Detailed Test Results
    html.append('<h2>Detailed Test Results</h2>')
    
    for test_name, test_folder in tests.items():
        html.append(f'<div class="test-section"><h3>{test_name}</h3>')
        
        # Try to load statistics.json first
        stats_path = report_dir / test_folder / 'html' / 'statistics.json'
        if stats_path.exists():
            stats = load_statistics_json(stats_path)
            if stats and 'Total' in stats:
                total = stats['Total']
                
                error_class = 'error-high' if total['errorPct'] > 10 else ('error-medium' if total['errorPct'] > 1 else 'error-low')
                
                html.append(f'''
                <table>
                    <tr>
                        <th colspan="2">Overall Metrics</th>
                    </tr>
                    <tr>
                        <td>Total Requests</td>
                        <td><strong>{int(total['sampleCount']):,}</strong></td>
                    </tr>
                    <tr>
                        <td>Successful Requests</td>
                        <td><strong>{int(total['sampleCount'] - total['errorCount']):,}</strong></td>
                    </tr>
                    <tr>
                        <td>Failed Requests</td>
                        <td><strong>{int(total['errorCount']):,}</strong></td>
                    </tr>
                    <tr>
                        <td>Error Rate</td>
                        <td class="{error_class}"><strong>{total['errorPct']:.2f}%</strong></td>
                    </tr>
                </table>
                
                <table>
                    <tr>
                        <th colspan="2">Response Times</th>
                    </tr>
                    <tr>
                        <td>Mean</td>
                        <td><strong>{total['meanResTime']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>Median</td>
                        <td><strong>{total['medianResTime']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>Min</td>
                        <td><strong>{total['minResTime']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>Max</td>
                        <td><strong>{total['maxResTime']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>90th Percentile</td>
                        <td><strong>{total['pct1ResTime']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>95th Percentile</td>
                        <td><strong>{total['pct2ResTime']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>99th Percentile</td>
                        <td><strong>{total['pct3ResTime']:.0f} ms</strong></td>
                    </tr>
                </table>
                
                <table>
                    <tr>
                        <th colspan="2">Throughput</th>
                    </tr>
                    <tr>
                        <td>Requests/sec</td>
                        <td><strong>{total['throughput']:.2f}</strong></td>
                    </tr>
                    <tr>
                        <td>Received KB/sec</td>
                        <td><strong>{total['receivedKBytesPerSec']:.2f}</strong></td>
                    </tr>
                    <tr>
                        <td>Sent KB/sec</td>
                        <td><strong>{total['sentKBytesPerSec']:.2f}</strong></td>
                    </tr>
                </table>
                ''')
                html.append('</div>')
                continue
        
        # Fallback to parsing JTL file
        jtl_path = report_dir / test_folder / 'results.jtl'
        if jtl_path.exists():
            metrics = parse_jtl(jtl_path)
            if metrics:
                error_class = 'error-high' if metrics['error_rate'] > 10 else ('error-medium' if metrics['error_rate'] > 1 else 'error-low')
                
                html.append(f'''
                <table>
                    <tr>
                        <th colspan="2">Overall Metrics</th>
                    </tr>
                    <tr>
                        <td>Total Requests</td>
                        <td><strong>{metrics['total_requests']:,}</strong></td>
                    </tr>
                    <tr>
                        <td>Failed Requests</td>
                        <td><strong>{metrics['error_count']:,}</strong></td>
                    </tr>
                    <tr>
                        <td>Error Rate</td>
                        <td class="{error_class}"><strong>{metrics['error_rate']:.2f}%</strong></td>
                    </tr>
                </table>
                
                <table>
                    <tr>
                        <th colspan="2">Response Times</th>
                    </tr>
                    <tr>
                        <td>Mean</td>
                        <td><strong>{metrics['mean_response_time']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>Median</td>
                        <td><strong>{metrics['median_response_time']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>Min</td>
                        <td><strong>{metrics['min_response_time']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>Max</td>
                        <td><strong>{metrics['max_response_time']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>90th Percentile</td>
                        <td><strong>{metrics['p90_response_time']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>95th Percentile</td>
                        <td><strong>{metrics['p95_response_time']:.0f} ms</strong></td>
                    </tr>
                    <tr>
                        <td>99th Percentile</td>
                        <td><strong>{metrics['p99_response_time']:.0f} ms</strong></td>
                    </tr>
                </table>
                ''')
            else:
                html.append('<p>No data available</p>')
        else:
            html.append('<p>Test not executed</p>')
        
        html.append('</div>')
    
    # Performance Goals Analysis
    html.append('<h2>Performance Goals Analysis</h2>')
    
    if baseline_stats_path.exists():
        baseline_stats = load_statistics_json(baseline_stats_path)
        if baseline_stats and 'Total' in baseline_stats:
            total = baseline_stats['Total']
            
            goal1_status = 'FAILED' if total['meanResTime'] > 2000 else 'PASSED'
            goal2_status = 'FAILED' if total['throughput'] < 500 else 'PASSED'
            goal3_status = 'FAILED' if total['errorPct'] > 1 else 'PASSED'
            
            html.append(f'''
            <table class="goal-table">
                <tr>
                    <th>Performance Goal</th>
                    <th>Target</th>
                    <th>Actual</th>
                    <th>Status</th>
                </tr>
                <tr>
                    <td>Response Time for Critical Transactions</td>
                    <td>&lt; 2000 ms</td>
                    <td><strong>{total['meanResTime']:.0f} ms</strong></td>
                    <td class="status-{'passed' if goal1_status == 'PASSED' else 'failed'}">{goal1_status}</td>
                </tr>
                <tr>
                    <td>Throughput</td>
                    <td>&gt; 500 req/sec</td>
                    <td><strong>{total['throughput']:.2f} req/sec</strong></td>
                    <td class="status-{'passed' if goal2_status == 'PASSED' else 'failed'}">{goal2_status}</td>
                </tr>
                <tr>
                    <td>Error Rate</td>
                    <td>&lt; 1%</td>
                    <td><strong>{total['errorPct']:.2f}%</strong></td>
                    <td class="status-{'passed' if goal3_status == 'PASSED' else 'failed'}">{goal3_status}</td>
                </tr>
            </table>
            ''')
    
    # Key Findings & Recommendations
    html.append('<h2>Key Findings & Recommendations</h2>')
    
    if baseline_stats_path.exists():
        baseline_stats = load_statistics_json(baseline_stats_path)
        if baseline_stats and 'Total' in baseline_stats:
            total = baseline_stats['Total']
            
            html.append('<div class="critical-issues">')
            html.append('<h3>Critical Issues</h3>')
            html.append('<ul>')
            if total['errorPct'] > 1:
                html.append(f"<li>High error rate ({total['errorPct']:.2f}%) exceeds acceptable threshold of 1%</li>")
            if total['meanResTime'] > 2000:
                html.append(f"<li>Mean response time ({total['meanResTime']:.0f}ms) exceeds 2-second target</li>")
            if total['throughput'] < 500:
                html.append(f"<li>Throughput ({total['throughput']:.2f} req/sec) below 500 req/sec target</li>")
            html.append('</ul>')
            html.append('</div>')
            
            html.append('<div class="recommendations">')
            html.append('<h3>Recommendations</h3>')
            html.append('<ul>')
            html.append('<li>Investigate high error rates in transaction flows (login, cart, checkout)</li>')
            html.append('<li>Optimize database queries and API response times</li>')
            html.append('<li>Consider implementing caching strategies for frequently accessed data</li>')
            html.append('<li>Review server resource allocation (CPU, memory, network bandwidth)</li>')
            html.append('<li>Implement connection pooling and optimize thread management</li>')
            html.append('<li>Consider implementing a Content Delivery Network (CDN) for static assets</li>')
            html.append('<li>Review and optimize application code for performance bottlenecks</li>')
            html.append('</ul>')
            html.append('</div>')
    
    # Footer
    html.append('''
    </div>
</body>
</html>
''')
    
    # Write HTML report to file
    html_content = ''.join(html)
    with open('PERFORMANCE_TEST_REPORT.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("HTML Performance Report generated successfully!")
    print("Report saved to: PERFORMANCE_TEST_REPORT.html")

if __name__ == '__main__':
    generate_html_report()
