# Quick Start Guide for CS50 Finance

## Current Status
✅ Application is fully implemented and ready to use!
✅ Flask server is running on http://127.0.0.1:5000

## Getting Started

### 1. Access the Application
Open your web browser and go to:
```
http://127.0.0.1:5000
```

### 2. Register an Account
- Click "Register" in the navigation bar
- Choose a username (must be unique)
- Enter a password and confirm it
- Click "Register"

### 3. You'll Start with $10,000 in Cash!

## What You Can Do

### Look Up Stock Quotes
1. Click "Quote" in the navigation
2. Enter a stock symbol (e.g., AAPL, NFLX, GOOGL, TSLA)
3. View the current price

### Buy Stocks
1. Click "Buy" in the navigation
2. Enter stock symbol
3. Enter number of shares
4. Click "Buy"
5. Your portfolio updates automatically!

### View Your Portfolio
- Click the "C$50 Finance" logo or go to home
- See all your stocks with current values
- View your cash balance and grand total

### Sell Stocks
1. Click "Sell" in the navigation
2. Select stock from dropdown (only shows stocks you own)
3. Enter number of shares to sell
4. Click "Sell"

### View Transaction History
- Click "History" in the navigation
- See all your buys and sells with timestamps

### Manage Your Account
- **Add Cash**: Add more funds to your account
- **Change Password**: Update your password anytime
- **Log Out**: Log out when done

## Popular Stock Symbols to Try

- **AAPL** - Apple Inc.
- **GOOGL** - Alphabet (Google)
- **MSFT** - Microsoft
- **TSLA** - Tesla
- **NFLX** - Netflix
- **AMZN** - Amazon
- **META** - Meta (Facebook)
- **NVDA** - NVIDIA

## Tips

1. **Start Small**: Buy a few shares first to get familiar
2. **Check Quotes**: Always check current price before buying
3. **Monitor Portfolio**: Watch how stock prices change in real-time
4. **Track History**: Use history to review your trading decisions
5. **Add Cash**: If you run out, use "Add Cash" feature

## Troubleshooting

### Can't Buy Stock?
- Make sure you have enough cash
- Check if symbol is valid
- Ensure shares is a positive number

### Can't Sell Stock?
- Stock must appear in dropdown (you must own it)
- Can't sell more shares than you own

### Invalid Symbol?
- Use uppercase letters (automatically converted)
- Try common symbols like AAPL or NFLX
- Symbol must be valid and traded

## For CS50 Submission

When ready to submit:

1. **Check your code style**:
   ```bash
   style50 app.py
   ```

2. **Run automated tests**:
   ```bash
   check50 cs50/problems/2025/x/finance
   ```

3. **Submit your work**:
   ```bash
   submit50 cs50/problems/2025/x/finance
   ```

## Need Help?

- Check `README.md` for detailed documentation
- See `IMPLEMENTATION_SUMMARY.md` for feature list
- All error messages are displayed clearly in the app

---

**Enjoy trading! 📈💰**
