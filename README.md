# HelperHelperBot

A small Python client for the Helper Helper API to list opportunities, fetch details, and (optionally) join a timeslot.

## Requirements

- Python 3.9+
- `requests`

## Usage

Get your token (hhtoken in cookies), find the surveys your organization requires, then use the `HelperAgent` class in `helperclient.py`:

```python
from helperclient import HelperAgent

agent = HelperAgent("YOUR_AUTH_CODE", []) #token, survey(s)
ops = agent.getOpportunities()
print(ops)

if ops:
    details = agent.getDetails(ops[0]["id"])
    print(details)
```