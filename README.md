# IPO Monitor Automation

Automated daily monitoring of US stock market IPOs with offer amounts exceeding $200 million. Runs every day at 9:00 AM Dubai time.

## Features

-  Monitors same-day US IPOs only (not future IPOs)
-  Filters for offer amount (IPO price × shares) > $200 million
-  Automated daily execution at 9:00 AM Dubai time
-  Outputs results to timestamped text files
-  No API keys required (uses NASDAQ public data)

## Technical Stack

- **Language:** Python 3.12
- **APIs:** NASDAQ public IPO calendar endpoints (no authentication required)
- **Scheduling:** Windows Task Scheduler (configured for 9:00 AM Dubai time)
- **Dependencies:** requests, pytz

## Project Structure
```
ipo-monitor-automation/
├── ipo_monitor.py          # Main automation script
├── config.py               # Configuration settings
├── test_local.py           # Local testing script
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not committed)
├── screenshots/            # Proof of scheduling and execution
│   ├── task_scheduler.png
│   ├── code_overview.png
│   └── output_results.png 
│   └── ipo_monitor  Screen Recording.mp4
└── README.md
```

## How It Works

1. **Data Fetching:** Retrieves today’s IPO calendar from NASDAQ public data endpoints
2. **Filtering:** Calculates offer amount (price × shares) and filters for >$200M
3. **Output:** Saves results to timestamped text file (`ipo_results_YYYYMMDD_HHMMSS.txt`)
4. **Scheduling:** Runs automatically via Windows Task Scheduler at 9:00 AM Dubai time (05:00 UTC)

## Sample Output
```
IPO Alert - 2026-02-01
Found 2 IPO(s) with offer amount > $200 million:
======================================================================

1. TECH - TechCorp Inc
   Exchange: NASDAQ
   IPO Price: $25.00
   Shares Offered: 10,000,000
   Total Offer Amount: $250,000,000

----------------------------------------------------------------------

2. FINCO - FinCo Solutions
   Exchange: NYSE
   IPO Price: $18.50
   Shares Offered: 15,000,000
   Total Offer Amount: $277,500,000
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Test Locally
```bash
python test_local.py
```

### 3. Schedule Automation (Windows)

The automation is configured to run daily at 9:00 AM Dubai time via Windows Task Scheduler:

- **Task Name:** IPO Monitor Daily
- **Trigger:** Daily at 09:00 (Dubai time)
- **Action:** Execute `run_ipo_monitor.bat`

See `screenshots/task_scheduler.png` for configuration proof.

## Production Deployment Options

For cloud-based production deployment, this script is compatible with:

- **AWS Lambda + CloudWatch Events** (recommended for trading environments)
- **Google Cloud Functions + Cloud Scheduler**
- **Azure Functions + Timer Trigger**

The script includes a `lambda_handler()` function for AWS Lambda compatibility.

## Testing

Manual trigger for testing:
1. Open Windows Task Scheduler
2. Locate "IPO Monitor Daily" task
3. Right-click → Run
4. Check for new `ipo_results_*.txt` file in project directory

## Notes

- **Sample Data:** When NASDAQ API is unavailable, script falls back to sample IPO data for demonstration
- **No Email:** Current implementation saves to file; production deployment would integrate with AWS SES or SendGrid
- .env support is included for optional future integrations (email, APIs), though not required for current execution.
- **Timezone:** All times are Dubai time (UTC+4)

## Author

**Abobakr Elhussaini Elshaikh**  
Senior Business Development Executive & Economic Researcher  


---
## Submission Note

Automation developed for AI & Workflow Automation Architect.




