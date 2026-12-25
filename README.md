# API Integration Practice

Small Python scripts that practise connecting systems through APIs: get data, change it, and send it on.

## Files

| File | What it does |
|------|--------------|
| `integration.py` | Gets a customer from one API, changes the data, and sends it to another (get → change → send) |
| `real_api.py` | Gets data from a real API with `requests` |
| `send_api.py` | Sends data to an API with POST |
| `practice_till.py` | Pretend till and warehouse: sales reduce stock, with a "not enough stock" check |


## Run

```
python -m pip install -r requirements.txt
python integration.py
```

## Key features

- **Functions with type hints**, so each step can be reused and tested.
- **Timeouts** on every request, so the script never waits forever.
- **Error handling** for API errors (such as 404) and connection problems.