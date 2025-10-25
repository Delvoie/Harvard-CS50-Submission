-- Keep a log of any SQL queries you execute as you solve the mystery.

-- Find the crime scene report for the theft on July 28, 2024 on Humphrey Street

SELECT *
FROM crime_scene_reports
WHERE year = 2024
  AND month = 7
  AND day = 28
  AND street = 'Humphrey Street';


-- Get all interviews from July 28, 2024

SELECT *
FROM interviews
WHERE year = 2024
  AND month = 7
  AND day = 28;


-- Find vehicles that left the bakery parking lot between 10:15 and 10:25

SELECT *
FROM bakery_security_logs
WHERE year = 2024
  AND month = 7
  AND day = 28
  AND hour = 10
  AND minute >= 15
  AND minute <= 25
  AND activity = 'exit';


-- Find people with license plates that left the bakery

SELECT *
FROM people
WHERE license_plate IN (?,?,?,?,?,?,?,?);


-- Find ATM withdrawals on Leggett Street on July 28, 2024

SELECT atm_transactions.*, people.name
FROM atm_transactions
JOIN bank_accounts ON atm_transactions.account_number = bank_accounts.account_number
JOIN people ON bank_accounts.person_id = people.id
WHERE atm_transactions.year = 2024
  AND atm_transactions.month = 7
  AND atm_transactions.day = 28
  AND atm_transactions.atm_location = 'Leggett Street'
  AND atm_transactions.transaction_type = 'withdraw';


-- Find phone calls under 60 seconds on July 28, 2024

SELECT phone_calls.*, p1.name AS caller_name, p2.name AS receiver_name
FROM phone_calls
JOIN people p1 ON phone_calls.caller = p1.phone_number
JOIN people p2 ON phone_calls.receiver = p2.phone_number
WHERE phone_calls.year = 2024
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60;


-- Find Fiftyville airport ID

SELECT *
FROM airports
WHERE city = 'Fiftyville';


-- Find earliest flight from Fiftyville on July 29, 2024

SELECT flights.*, 
       origin.city AS origin_city,
       destination.city AS destination_city,
       destination.full_name AS destination_airport
FROM flights
JOIN airports origin ON flights.origin_airport_id = origin.id
JOIN airports destination ON flights.destination_airport_id = destination.id
WHERE flights.origin_airport_id = 8
  AND flights.year = 2024
  AND flights.month = 7
  AND flights.day = 29
ORDER BY flights.hour, flights.minute
LIMIT 1;


-- Find passengers on flight 36

SELECT passengers.*, people.name, people.phone_number, people.license_plate
FROM passengers
JOIN people ON passengers.passport_number = people.passport_number
WHERE passengers.flight_id = 36;


-- Find suspects who match ALL criteria: left bakery, withdrew from ATM, called someone, took earliest flight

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
  AND passengers.flight_id = 36;


-- Find who the thief called on July 28, 2024

SELECT people.name, phone_calls.receiver
FROM phone_calls
JOIN people ON phone_calls.receiver = people.phone_number
WHERE phone_calls.caller = '(367) 555-5533'
  AND phone_calls.year = 2024
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60;

