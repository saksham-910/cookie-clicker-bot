```markdown
# Cookie Clicker Bot 🍪🤖

An automated bot that plays Cookie Clicker using Selenium, 
clicking the cookie continuously while intelligently purchasing 
the most expensive affordable upgrade every 5 seconds.

## What it does
Opens the Cookie Clicker web game, dismisses the language 
selection popup, then runs for 5 minutes:
- Clicks the cookie continuously to generate cookies
- Every 5 seconds, checks all available upgrades in the store
- Compares upgrade prices against current cookie count
- Purchases the most expensive upgrade it can currently afford
- Prints the final cookie count once the timer ends

## How to run
1. Install dependencies:
```
pip install selenium
```
2. Run the script:
```
cookie_clicker_bot.py
```
3. Watch the bot play automatically for 5 minutes

## Results
Achieved 662 cookies in a 5-minute run (~2.2 cookies/second).

## Concepts used
- Browser automation with Selenium WebDriver
- Element location strategies (By.ID, dynamic element IDs)
- Handling stale element references
- Lambda functions and max() with custom key
- Time-based loop control (timed execution windows)
- Exception handling for unstable/dynamic web elements

## Notes
Cookie Clicker has anti-cheat detection that can reset progress 
if clicking/purchasing patterns appear too fast or robotic. The 
bot's timing (checking upgrades every 5 seconds rather than 
continuously) helps avoid triggering this.
```
