# JMeter Performance Testing - DemoBlaze Application

## Project Overview
This project contains comprehensive performance testing for the DemoBlaze application using Apache JMeter, with automated CI/CD integration via GitHub Actions.

## 📦 Project Deliverables

### 1. Performance Test Plan Documentation
- **File**: `Demoblaze_Performance_Test.jmx`
- JMeter test plan covering:
  - User login
  - Product search
  - Product details page
  - Cart functionality
  - Checkout process

### 2. HTML Dashboard Reports
Located in `reports/` directory:
- **Baseline Test (50 users)**: `reports/01_Baseline_Test_Report.html`
- **Load Test (150 users)**: `reports/02_Load_Test_Report.html`
- **Stress Test (500 users)**: `reports/03_Stress_Test_Report.html`
- **Endurance Test**: `reports/04_Endurance_Test_Report.html`

Each HTML report includes:
- Response time percentiles (90th, 95th, 99th)
- Throughput over time
- Error rates over time
- Detailed transaction metrics

### 3. Final Performance Report Summary
- **Word Document**: `Final_Performance_Summary_Report.docx`

Report includes:
- Executive Summary
- Detailed test results for all phases
- Performance goals analysis
- Key findings and recommendations

### 4. CI/CD Integration
- **GitHub Actions Workflow**: `.github/workflows/performance.yml`
- Automated performance tests on push/PR
- Email notifications with test results
- Slack notifications with test results
- Automatic HTML report generation
- Artifact upload for all test reports

## 🎯 Performance Goals

| Metric | Target | Status |
|--------|--------|--------|
| Response Time | < 2,000ms | ❌ FAIL (6,560ms) |
| Throughput | > 500 req/sec | ❌ FAIL (15.37 req/sec) |
| Error Rate | < 1% | ❌ FAIL (40.79%) |

## 🚀 Running Tests Locally

### Prerequisites
- Apache JMeter 5.6.2+

### Run Individual Tests
```bash
# Baseline Test (50 users)
./jmeter/bin/jmeter -n -t Demoblaze_Performance_Test.jmx -l reports/baseline/results.jtl -Jusers=50 -e -o reports/baseline/html

# Load Test (150 users)
./jmeter/bin/jmeter -n -t Demoblaze_Performance_Test.jmx -l reports/load/results.jtl -Jusers=150 -e -o reports/load/html

# Peak Load Test (300 users)
./jmeter/bin/jmeter -n -t Demoblaze_Performance_Test.jmx -l reports/peak/results.jtl -Jusers=300 -e -o reports/peak/html

# Stress Test (500 users)
./jmeter/bin/jmeter -n -t Demoblaze_Performance_Test.jmx -l reports/stress/results.jtl -Jusers=500 -e -o reports/stress/html
```

## 📧 Notifications Setup

### Email Notifications
Add these secrets to your GitHub repository:
- `EMAIL_USERNAME`: Your Gmail address
- `EMAIL_PASSWORD`: Gmail App Password
- `EMAIL_TO`: Recipient email address

### Slack Notifications
Add this secret to your GitHub repository:
- `SLACK_WEBHOOK_URL`: Your Slack Incoming Webhook URL

See setup instructions in the workflow comments.

## 📊 Test Scenarios

### Baseline Test (50 users)
- Light load to establish performance baseline
- Validates system under normal conditions

### Load Test (150 users)
- Medium load to test typical usage patterns
- Evaluates system scalability

### Peak Load Test (300 users)
- High load to simulate peak traffic
- Tests system limits under heavy usage

### Stress Test (500 users)
- Beyond capacity testing
- Identifies breaking points
- Expected to have failures

### Endurance Test
- Extended duration testing
- Validates system stability over time
- Checks for memory leaks and resource exhaustion

## 🔍 Key Findings

### Critical Issues
- High error rate (40.79%) exceeds acceptable threshold
- Mean response time (6,560ms) exceeds 2-second target
- Throughput (15.37 req/sec) below 500 req/sec target

### Recommendations
1. Investigate high error rates in transaction flows
2. Optimize database queries and API response times
3. Implement caching strategies
4. Review server resource allocation
5. Implement connection pooling
6. Consider CDN for static assets
7. Optimize application code

## 📁 Project Structure
```
DemoBlaze/
├── .github/
│   └── workflows/
│       └── performance.yml              # CI/CD workflow
├── reports/
│   ├── 01_Baseline_Test_Report.html    # Baseline test report
│   ├── 02_Load_Test_Report.html        # Load test report
│   ├── 03_Stress_Test_Report.html      # Stress test report
│   └── 04_Endurance_Test_Report.html   # Endurance test report
├── Demoblaze_Performance_Test.jmx      # JMeter test plan
├── Final_Performance_Summary_Report.docx # Final summary report
└── README.md                           # This file
```

## 🛠️ Tools & Technologies
- **Apache JMeter 5.6.2**: Performance testing tool
- **GitHub Actions**: CI/CD automation
- **Gmail SMTP**: Email notifications
- **Slack Webhooks**: Slack notifications

## 📝 License
This project is for educational and testing purposes.

## 👥 Contributors
- Performance Testing Team
- CI/CD Integration Team

## 📞 Support
For issues or questions, please open an issue in the GitHub repository.
