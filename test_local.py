"""
Local test runner for IPO Monitor automation
"""

from ipo_monitor import lambda_handler

if __name__ == "__main__":
    print("Running local test...\n")
    result = lambda_handler()
    print(f"\n✅ Test Complete. Result summary: {result}")
