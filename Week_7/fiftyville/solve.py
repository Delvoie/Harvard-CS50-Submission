import sqlite3

# Connect to the database
conn = sqlite3.connect('fiftyville.db')
cursor = conn.cursor()

log_queries = []

def run_query(description, query):
    """Run a query and log it"""
    print(f"\n{'='*80}")
    print(f"QUERY: {description}")
    print(f"{'='*80}")
    print(query)
    print(f"{'-'*80}")
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    # Get column names
    columns = [description[0] for description in cursor.description]
    
    # Print results
    if results:
        print(f"Found {len(results)} result(s):")
        for row in results:
            print(dict(zip(columns, row)))
    else:
        print("No results found.")
    
    # Log the query
    log_queries.append(f"-- {description}\n{query}\n")
    
    return results

# Step 1: Find the crime scene report
print("\n" + "🔍 STEP 1: Find the crime scene report for July 28, 2024 on Humphrey Street")
results = run_query(
    "Find the crime scene report for the theft on July 28, 2024 on Humphrey Street",
    """
SELECT *
FROM crime_scene_reports
WHERE year = 2024
  AND month = 7
  AND day = 28
  AND street = 'Humphrey Street';
"""
)

# Step 2: Get witness interviews
print("\n" + "🔍 STEP 2: Get interviews from witnesses on the same day")
results = run_query(
    "Get all interviews from July 28, 2024",
    """
SELECT *
FROM interviews
WHERE year = 2024
  AND month = 7
  AND day = 28;
"""
)

# Step 3: Check bakery security logs (witnesses mentioned the bakery)
print("\n" + "🔍 STEP 3: Check bakery security logs within 10 minutes of theft (10:15am)")
results = run_query(
    "Find vehicles that left the bakery parking lot between 10:15 and 10:25",
    """
SELECT *
FROM bakery_security_logs
WHERE year = 2024
  AND month = 7
  AND day = 28
  AND hour = 10
  AND minute >= 15
  AND minute <= 25
  AND activity = 'exit';
"""
)

# Step 4: Get people with those license plates
print("\n" + "🔍 STEP 4: Find people associated with those license plates")
license_plates = [row[7] for row in results]  # license_plate is column 7
placeholders = ','.join(['?' for _ in license_plates])
query = f"""
SELECT *
FROM people
WHERE license_plate IN ({placeholders});
"""
cursor.execute(query, license_plates)
suspect_results = cursor.fetchall()
columns = [description[0] for description in cursor.description]
print(f"Found {len(suspect_results)} suspect(s):")
for row in suspect_results:
    print(dict(zip(columns, row)))
log_queries.append(f"-- Find people with license plates that left the bakery\n{query}\n")

# Step 5: Check ATM transactions on Leggett Street on July 28
print("\n" + "🔍 STEP 5: Check ATM withdrawals on Leggett Street on July 28, 2024")
results = run_query(
    "Find ATM withdrawals on Leggett Street on July 28, 2024",
    """
SELECT atm_transactions.*, people.name
FROM atm_transactions
JOIN bank_accounts ON atm_transactions.account_number = bank_accounts.account_number
JOIN people ON bank_accounts.person_id = people.id
WHERE atm_transactions.year = 2024
  AND atm_transactions.month = 7
  AND atm_transactions.day = 28
  AND atm_transactions.atm_location = 'Leggett Street'
  AND atm_transactions.transaction_type = 'withdraw';
"""
)

# Step 6: Check phone calls under 60 seconds on July 28
print("\n" + "🔍 STEP 6: Check phone calls under 60 seconds on July 28, 2024")
results = run_query(
    "Find phone calls under 60 seconds on July 28, 2024",
    """
SELECT phone_calls.*, p1.name AS caller_name, p2.name AS receiver_name
FROM phone_calls
JOIN people p1 ON phone_calls.caller = p1.phone_number
JOIN people p2 ON phone_calls.receiver = p2.phone_number
WHERE phone_calls.year = 2024
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60;
"""
)

# Step 7: Find earliest flight out of Fiftyville on July 29
print("\n" + "🔍 STEP 7: Find the earliest flight out of Fiftyville on July 29, 2024")
results = run_query(
    "Find Fiftyville airport ID",
    """
SELECT *
FROM airports
WHERE city = 'Fiftyville';
"""
)

fiftyville_airport_id = results[0][0] if results else None

results = run_query(
    "Find earliest flight from Fiftyville on July 29, 2024",
    f"""
SELECT flights.*, 
       origin.city AS origin_city,
       destination.city AS destination_city,
       destination.full_name AS destination_airport
FROM flights
JOIN airports origin ON flights.origin_airport_id = origin.id
JOIN airports destination ON flights.destination_airport_id = destination.id
WHERE flights.origin_airport_id = {fiftyville_airport_id}
  AND flights.year = 2024
  AND flights.month = 7
  AND flights.day = 29
ORDER BY flights.hour, flights.minute
LIMIT 1;
"""
)

# Step 8: Get passengers on that flight
if results:
    flight_id = results[0][0]
    print("\n" + f"🔍 STEP 8: Get passengers on flight {flight_id}")
    results = run_query(
        f"Find passengers on flight {flight_id}",
        f"""
SELECT passengers.*, people.name, people.phone_number, people.license_plate
FROM passengers
JOIN people ON passengers.passport_number = people.passport_number
WHERE passengers.flight_id = {flight_id};
"""
    )

# Step 9: Cross-reference all clues to find the thief
print("\n" + "🔍 STEP 9: Cross-reference all clues to identify the thief")
results = run_query(
    "Find suspects who match ALL criteria: left bakery, withdrew from ATM, called someone, took earliest flight",
    f"""
SELECT DISTINCT people.name, 
       people.phone_number,
       people.passport_number,
       people.license_plate
FROM people
-- Must have left bakery between 10:15 and 10:25
JOIN bakery_security_logs 
  ON people.license_plate = bakery_security_logs.license_plate
  AND bakery_security_logs.year = 2024
  AND bakery_security_logs.month = 7
  AND bakery_security_logs.day = 28
  AND bakery_security_logs.hour = 10
  AND bakery_security_logs.minute >= 15
  AND bakery_security_logs.minute <= 25
  AND bakery_security_logs.activity = 'exit'
-- Must have withdrawn from ATM on Leggett Street
JOIN bank_accounts 
  ON people.id = bank_accounts.person_id
JOIN atm_transactions 
  ON bank_accounts.account_number = atm_transactions.account_number
  AND atm_transactions.year = 2024
  AND atm_transactions.month = 7
  AND atm_transactions.day = 28
  AND atm_transactions.atm_location = 'Leggett Street'
  AND atm_transactions.transaction_type = 'withdraw'
-- Must have made a call under 60 seconds
JOIN phone_calls 
  ON people.phone_number = phone_calls.caller
  AND phone_calls.year = 2024
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60
-- Must be on the earliest flight on July 29
JOIN passengers 
  ON people.passport_number = passengers.passport_number
  AND passengers.flight_id = {flight_id};
"""
)

# Step 10: Find the accomplice (who received the call)
if results:
    thief_phone = results[0][1]
    print("\n" + "🔍 STEP 10: Find the accomplice (who received the call from the thief)")
    results2 = run_query(
        "Find who the thief called on July 28, 2024",
        f"""
SELECT people.name, phone_calls.receiver
FROM phone_calls
JOIN people ON phone_calls.receiver = people.phone_number
WHERE phone_calls.caller = '{thief_phone}'
  AND phone_calls.year = 2024
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60;
"""
    )

# Save log to file
print("\n" + "="*80)
print("Saving queries to log.sql...")
with open('log.sql', 'w') as f:
    f.write("-- Keep a log of any SQL queries you execute as you solve the mystery.\n\n")
    f.write('\n'.join(log_queries))
print("Done!")

conn.close()

print("\n" + "="*80)
print("🎉 INVESTIGATION COMPLETE!")
print("="*80)
