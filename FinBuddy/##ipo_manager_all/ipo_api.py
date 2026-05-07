import requests
from datetime import datetime

class IPOApi:
    def __init__(self):
        # Using a free IPO API (you can replace with actual API)
        self.base_url = "https://api.example.com/ipos"  # Replace with actual API
    
    def fetch_live_ipos(self):
        """Fetch live IPOs from API - Mock implementation"""
        # Mock data for demonstration
        mock_ipos = [
            {
                'name': 'TechCorp IPO',
                'company': 'TechCorp Ltd',
                'price_range': '₹100-120',
                'lot_size': 100,
                'open_date': '2024-01-15',
                'close_date': '2024-01-17',
                'status': 'live'
            },
            {
                'name': 'FinanceInc IPO',
                'company': 'Finance Inc',
                'price_range': '₹200-250',
                'lot_size': 50,
                'open_date': '2024-01-20',
                'close_date': '2024-01-22',
                'status': 'upcoming'
            }
        ]
        return mock_ipos
    
    def fetch_upcoming_ipos(self):
        """Fetch upcoming IPOs"""
        try:
            # Replace with actual API call
            # response = requests.get(f"{self.base_url}/upcoming")
            # return response.json()
            
            # Mock implementation
            return [
                {
                    'name': 'StartupXYZ IPO',
                    'company': 'StartupXYZ Pvt Ltd',
                    'price_range': '₹80-100',
                    'lot_size': 150,
                    'open_date': '2024-02-01',
                    'close_date': '2024-02-03',
                    'status': 'upcoming'
                }
            ]
        except Exception as e:
            print(f"Error fetching IPOs: {e}")
            return []
    
    def update_ipo_status(self, ipo_data):
        """Update IPO status based on dates"""
        today = datetime.now().date()
        open_date = datetime.strptime(ipo_data['open_date'], '%Y-%m-%d').date()
        close_date = datetime.strptime(ipo_data['close_date'], '%Y-%m-%d').date()
        
        if today < open_date:
            return 'upcoming'
        elif open_date <= today <= close_date:
            return 'live'
        else:
            return 'closed'