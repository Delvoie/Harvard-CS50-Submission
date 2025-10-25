# C$50 Finance - Implementation Complete

This is a complete implementation of the CS50 Finance web application, a stock trading simulator.

## Features Implemented

### Core Features

1. **Register** (`/register`)
   - User registration with username and password
   - Password confirmation validation
   - Duplicate username prevention
   - Automatic password hashing using Werkzeug

2. **Quote** (`/quote`)
   - Look up real-time stock prices
   - Displays company name, symbol, and current price
   - Uses CS50's finance API for stock data

3. **Buy** (`/buy`)
   - Purchase stocks with validation
   - Checks for sufficient funds
   - Records transactions in database
   - Updates user's cash balance

4. **Index** (`/`)
   - Portfolio overview showing all owned stocks
   - Displays shares, current prices, and total values
   - Shows cash balance and grand total
   - Real-time stock prices

5. **Sell** (`/sell`)
   - Sell owned stocks
   - Dropdown menu showing only owned stocks
   - Validates share quantity
   - Updates cash balance and records transaction

6. **History** (`/history`)
   - Complete transaction history
   - Shows all buys and sells
   - Displays symbol, shares, price, type, and timestamp

### Personal Touch Features

7. **Change Password** (`/change_password`)
   - Allows users to change their password
   - Validates current password
   - Requires password confirmation

8. **Add Cash** (`/add_cash`)
   - Allows users to add funds to their account
   - Useful for simulating deposits

## Database Schema

### Existing Tables
- **users**: Stores user accounts with username, password hash, and cash balance

### New Tables
- **transactions**: Stores all buy/sell transactions
  - id (PRIMARY KEY)
  - user_id (FOREIGN KEY to users)
  - symbol (stock symbol)
  - shares (number of shares)
  - price (price per share at transaction time)
  - transaction_type (BUY or SELL)
  - timestamp (when transaction occurred)
  
### Indexes
- idx_transactions_user_id: For faster user-specific queries
- idx_transactions_symbol: For faster symbol lookups
- idx_transactions_user_symbol: For portfolio queries

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install cs50 Flask Flask-Session requests
   ```

2. **Setup Database**
   ```bash
   python setup_db.py
   ```

3. **Run the Application**
   ```bash
   python -m flask run
   ```

4. **Access the Application**
   Open your browser and navigate to `http://127.0.0.1:5000`

## File Structure

```
finance/
├── app.py                  # Main application with all routes
├── helpers.py              # Helper functions (apology, login_required, lookup, usd)
├── finance.db              # SQLite database
├── setup_db.py             # Database setup script
├── requirements.txt        # Python dependencies
├── static/
│   ├── favicon.ico
│   ├── styles.css
│   └── I_heart_validator.png
└── templates/
    ├── layout.html         # Base template
    ├── login.html          # Login page
    ├── register.html       # Registration page
    ├── quote.html          # Quote lookup form
    ├── quoted.html         # Quote results
    ├── buy.html            # Buy stocks form
    ├── sell.html           # Sell stocks form
    ├── index.html          # Portfolio page
    ├── history.html        # Transaction history
    ├── change_password.html # Change password form
    ├── add_cash.html       # Add cash form
    └── apology.html        # Error page
```

## Implementation Details

### Security
- Passwords are hashed using Werkzeug's `generate_password_hash`
- SQL injection prevention using parameterized queries
- Session-based authentication
- Server-side validation for all inputs

### Validation
- Username uniqueness enforced via database UNIQUE constraint
- Password confirmation matching
- Positive integer validation for shares
- Sufficient funds checking before purchases
- Stock symbol validation via API lookup
- Share ownership verification before selling

### User Experience
- Flash messages for successful operations
- Clear error messages via apology function
- Responsive Bootstrap-based design
- Navigation bar shows different options for logged-in vs logged-out users
- Dropdown menu in sell page for convenience

## Testing

To test the application:

1. Register a new user account
2. Add cash to your account (optional)
3. Look up stock quotes (e.g., NFLX, AAPL, GOOGL)
4. Buy some shares
5. View your portfolio on the index page
6. Sell some shares
7. Check your transaction history
8. Change your password
9. Add more cash

## API

The application uses CS50's finance API for stock quotes:
- Endpoint: `https://finance.cs50.io/quote?symbol=SYMBOL`
- Returns: Company name, current price, and symbol

## Notes

- Stock prices are real-time but not live market prices
- Initial cash balance for new users: $10,000
- All monetary values are formatted as USD
- Transactions are stored permanently for history tracking
- Portfolio values update in real-time based on current stock prices
