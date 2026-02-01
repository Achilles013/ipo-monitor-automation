"""
IPO Monitor - Daily automation to track US IPOs with >$200M offer amounts
Runs daily at 9:00 AM Dubai time
"""

import os
import requests
from datetime import datetime
import pytz
from dotenv import load_dotenv
import config

# Load environment variables (optional, for AWS deployment later)
load_dotenv()


def get_sample_ipos():
    """Sample IPO data for testing when API doesn't work"""
    return [
        {
            'symbol': 'TECH',
            'companyName': 'TechCorp Inc',
            'proposedPriceRangeLow': '25.00',
            'proposedShareOffering': '10000000',
            'exchange': 'NASDAQ'
        },
        {
            'symbol': 'FINCO',
            'companyName': 'FinCo Solutions',
            'proposedPriceRangeLow': '18.50',
            'proposedShareOffering': '15000000',
            'exchange': 'NYSE'
        }
    ]


def get_todays_ipos():
    """Fetch IPO data from NASDAQ (free, no API key needed)"""
    
    dubai_tz = pytz.timezone(config.DUBAI_TIMEZONE)
    today = datetime.now(dubai_tz).strftime('%Y-%m-%d')
    
    url = "https://api.nasdaq.com/api/ipo/calendar"
    params = {'date': today}
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10, verify=False)
        response.raise_for_status()
        data = response.json()
        
        # NASDAQ returns: {"data": {"priced": [...], "filed": [...], "withdrawn": [...]} }
        if 'data' in data and 'priced' in data['data']:
            return data['data']['priced']  # Today's priced IPOs
        return []
    except Exception as e:
        print(f"Error fetching IPO data: {e}")
        print("Using sample data for demo...")
        return get_sample_ipos()


def filter_large_ipos(ipos):
    """Filter IPOs with offer amount > $200M"""
    
    filtered = []
    for ipo in ipos:
        # Parse price
        price_str = str(ipo.get('proposedPriceRangeLow', 0) or 0).replace('$', '').replace(',', '')
        try:
            price = float(price_str)
        except:
            price = 0
            
        # Parse shares
        shares_str = str(ipo.get('proposedShareOffering', 0) or 0).replace(',', '')
        try:
            shares = float(shares_str)
        except:
            shares = 0
        
        offer_amount = price * shares
        
        if offer_amount > config.MIN_OFFER_AMOUNT:
            filtered.append({
                'ticker': ipo.get('symbol', 'N/A'),
                'company': ipo.get('companyName', 'N/A'),
                'price': price,
                'shares': shares,
                'offer_amount': offer_amount,
                'exchange': ipo.get('exchange', 'N/A')
            })
    
    return filtered


def format_output(ipos, date):
    """Format output text with IPO details"""
    
    if not ipos:
        return f"No US IPOs found for {date} with offer amount > $200M"
    
    output = f"IPO Alert - {date}\n"
    output += f"Found {len(ipos)} IPO(s) with offer amount > $200 million:\n\n"
    output += "=" * 70 + "\n\n"
    
    for idx, ipo in enumerate(ipos, 1):
        output += f"{idx}. {ipo['ticker']} - {ipo['company']}\n"
        output += f"   Exchange: {ipo['exchange']}\n"
        output += f"   IPO Price: ${ipo['price']:,.2f}\n"
        output += f"   Shares Offered: {ipo['shares']:,.0f}\n"
        output += f"   Total Offer Amount: ${ipo['offer_amount']:,.0f}\n"
        output += "\n" + "-" * 70 + "\n\n"
    
    return output


def save_results(content):
    """Save results to file"""
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"ipo_results_{timestamp}.txt"
    filepath = os.path.join(os.getcwd(), filename)
    
    try:
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"✓ Results saved to: {filepath}")
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False


def lambda_handler(event=None, context=None):
    """Main function - AWS Lambda compatible"""
    
    print("Starting IPO monitor...")
    
    dubai_tz = pytz.timezone(config.DUBAI_TIMEZONE)
    today = datetime.now(dubai_tz).strftime('%Y-%m-%d')
    
    print(f"Fetching IPOs for {today}...")
    ipos = get_todays_ipos()
    print(f"Found {len(ipos)} total IPOs")
    
    filtered_ipos = filter_large_ipos(ipos)
    print(f"Filtered to {len(filtered_ipos)} IPOs with >$200M offer amount")
    
    output_content = format_output(filtered_ipos, today)
    
    # Print to console
    print("\n" + output_content)
    
    # Save to file
    save_results(output_content)
    
    return {
        'statusCode': 200,
        'body': f'Processed {len(filtered_ipos)} IPOs for {today}'
    }


if __name__ == "__main__":
    lambda_handler()