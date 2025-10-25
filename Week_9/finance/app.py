import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    # Get user's cash balance
    user = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
    cash = user[0]["cash"]

    # Get user's stock holdings (sum of all transactions per symbol)
    holdings = db.execute("""
        SELECT symbol, SUM(CASE WHEN transaction_type = 'BUY' THEN shares ELSE -shares END) as total_shares
        FROM transactions
        WHERE user_id = ?
        GROUP BY symbol
        HAVING total_shares > 0
    """, session["user_id"])

    # Build portfolio with current prices
    stocks = []
    grand_total = cash

    for holding in holdings:
        quote = lookup(holding["symbol"])
        if quote:
            total_value = quote["price"] * holding["total_shares"]
            stocks.append({
                "symbol": holding["symbol"],
                "name": quote["name"],
                "shares": holding["total_shares"],
                "price": quote["price"],
                "total": total_value
            })
            grand_total += total_value

    return render_template("index.html", stocks=stocks, cash=cash, grand_total=grand_total)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure symbol was submitted
        if not request.form.get("symbol"):
            return apology("must provide symbol", 400)

        # Ensure shares was submitted
        if not request.form.get("shares"):
            return apology("must provide shares", 400)

        # Ensure shares is a positive integer
        try:
            shares = int(request.form.get("shares"))
            if shares <= 0:
                return apology("shares must be positive", 400)
        except ValueError:
            return apology("shares must be a positive integer", 400)

        # Look up the stock quote
        quote = lookup(request.form.get("symbol"))

        # Ensure symbol is valid
        if quote is None:
            return apology("invalid symbol", 400)

        # Calculate total cost
        total_cost = quote["price"] * shares

        # Get user's current cash balance
        user = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
        cash = user[0]["cash"]

        # Ensure user has enough cash
        if cash < total_cost:
            return apology("can't afford", 400)

        # Update user's cash balance
        db.execute("UPDATE users SET cash = cash - ? WHERE id = ?", total_cost, session["user_id"])

        # Record the transaction
        db.execute(
            "INSERT INTO transactions (user_id, symbol, shares, price, transaction_type) VALUES (?, ?, ?, ?, ?)",
            session["user_id"],
            quote["symbol"],
            shares,
            quote["price"],
            "BUY"
        )

        # Flash success message
        flash(f"Bought {shares} shares of {quote['symbol']} for {usd(total_cost)}!")

        # Redirect to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    # Get all transactions for the user
    transactions = db.execute("""
        SELECT symbol, shares, price, transaction_type, timestamp
        FROM transactions
        WHERE user_id = ?
        ORDER BY timestamp DESC
    """, session["user_id"])

    return render_template("history.html", transactions=transactions)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure symbol was submitted
        if not request.form.get("symbol"):
            return apology("must provide symbol", 400)

        # Look up the stock quote
        quote = lookup(request.form.get("symbol"))

        # Ensure symbol is valid
        if quote is None:
            return apology("invalid symbol", 400)

        # Display the quote
        return render_template("quoted.html", name=quote["name"], symbol=quote["symbol"], price=quote["price"])

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 400)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 400)

        # Ensure confirmation was submitted
        elif not request.form.get("confirmation"):
            return apology("must confirm password", 400)

        # Ensure passwords match
        elif request.form.get("password") != request.form.get("confirmation"):
            return apology("passwords do not match", 400)

        # Try to insert new user into database
        try:
            user_id = db.execute(
                "INSERT INTO users (username, hash) VALUES (?, ?)",
                request.form.get("username"),
                generate_password_hash(request.form.get("password"))
            )
        except ValueError:
            # Username already exists
            return apology("username already exists", 400)

        # Remember which user has logged in
        session["user_id"] = user_id

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure symbol was submitted
        if not request.form.get("symbol"):
            return apology("must provide symbol", 400)

        # Ensure shares was submitted
        if not request.form.get("shares"):
            return apology("must provide shares", 400)

        # Ensure shares is a positive integer
        try:
            shares = int(request.form.get("shares"))
            if shares <= 0:
                return apology("shares must be positive", 400)
        except ValueError:
            return apology("shares must be a positive integer", 400)

        symbol = request.form.get("symbol")

        # Check how many shares user owns
        holdings = db.execute("""
            SELECT SUM(CASE WHEN transaction_type = 'BUY' THEN shares ELSE -shares END) as total_shares
            FROM transactions
            WHERE user_id = ? AND symbol = ?
            GROUP BY symbol
        """, session["user_id"], symbol)

        # Ensure user owns enough shares
        if not holdings or holdings[0]["total_shares"] < shares:
            return apology("too many shares", 400)

        # Look up the stock quote
        quote = lookup(symbol)

        # Ensure symbol is valid
        if quote is None:
            return apology("invalid symbol", 400)

        # Calculate total sale value
        total_sale = quote["price"] * shares

        # Update user's cash balance
        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?", total_sale, session["user_id"])

        # Record the transaction
        db.execute(
            "INSERT INTO transactions (user_id, symbol, shares, price, transaction_type) VALUES (?, ?, ?, ?, ?)",
            session["user_id"],
            quote["symbol"],
            shares,
            quote["price"],
            "SELL"
        )

        # Flash success message
        flash(f"Sold {shares} shares of {quote['symbol']} for {usd(total_sale)}!")

        # Redirect to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        # Get user's stock symbols
        holdings = db.execute("""
            SELECT symbol
            FROM transactions
            WHERE user_id = ?
            GROUP BY symbol
            HAVING SUM(CASE WHEN transaction_type = 'BUY' THEN shares ELSE -shares END) > 0
        """, session["user_id"])

        symbols = [row["symbol"] for row in holdings]

        return render_template("sell.html", symbols=symbols)


@app.route("/change_password", methods=["GET", "POST"])
@login_required
def change_password():
    """Allow user to change password"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure old password was submitted
        if not request.form.get("old_password"):
            return apology("must provide current password", 400)

        # Ensure new password was submitted
        if not request.form.get("new_password"):
            return apology("must provide new password", 400)

        # Ensure confirmation was submitted
        if not request.form.get("confirmation"):
            return apology("must confirm new password", 400)

        # Ensure new passwords match
        if request.form.get("new_password") != request.form.get("confirmation"):
            return apology("new passwords do not match", 400)

        # Get user's current password hash
        user = db.execute("SELECT hash FROM users WHERE id = ?", session["user_id"])

        # Verify old password
        if not check_password_hash(user[0]["hash"], request.form.get("old_password")):
            return apology("invalid current password", 400)

        # Update password
        db.execute(
            "UPDATE users SET hash = ? WHERE id = ?",
            generate_password_hash(request.form.get("new_password")),
            session["user_id"]
        )

        # Flash success message
        flash("Password changed successfully!")

        # Redirect to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("change_password.html")


@app.route("/add_cash", methods=["GET", "POST"])
@login_required
def add_cash():
    """Allow user to add cash to account"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure amount was submitted
        if not request.form.get("amount"):
            return apology("must provide amount", 400)

        # Ensure amount is a positive number
        try:
            amount = float(request.form.get("amount"))
            if amount <= 0:
                return apology("amount must be positive", 400)
        except ValueError:
            return apology("amount must be a positive number", 400)

        # Update user's cash balance
        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?", amount, session["user_id"])

        # Flash success message
        flash(f"Added {usd(amount)} to your account!")

        # Redirect to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("add_cash.html")
