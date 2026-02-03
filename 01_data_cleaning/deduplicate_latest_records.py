from pprint import pprint
# ================== COLOR CODES FOR TERMINAL ==================
GREEN = "\033[92m"
RESET = "\033[0m"
# ============================================================
# 🧠 PROBLEM: Latest Event Per User (Deduplicate by Timestamp)
# ------------------------------------------------------------
# Difficulty: Medium
# Domain: Data Engineering (ETL / CDC / Event Streams)
# Patterns: "latest record per key", upsert, deduplication
#
# Real-world context:
# - Keeping the latest customer profile update (CDC)
# - Selecting the most recent device heartbeat per device_id
# - Choosing the latest order status per order_id
# ============================================================

# ============================================================
# ❓ TASK
# Return a new list keeping ONLY the latest record per user_id.

# --------------------------
# ✅ EXPECTED OUTPUT
# --------------------------
expected = [
    {"user_id": 1, "timestamp": "2024-01-01T10:02:00", "value": 15},
    {"user_id": 2, "timestamp": "2024-01-01T10:03:00", "value": 20},
    {"user_id": 3, "timestamp": "2024-01-01T10:05:00", "value": 9},
    {"user_id": 4, "timestamp": "2024-01-01T10:04:00", "value": 12},
]
# ============================================================

# --------------------------
# 📦 INPUT DATA (EVENTS)
# --------------------------
events = [
    {"user_id": 1, "timestamp": "2024-01-01T10:00:00", "value": 10},
    {"user_id": 2, "timestamp": "2024-01-01T10:01:00", "value": 5},
    {"user_id": 1, "timestamp": "2024-01-01T10:02:00", "value": 15},
    {"user_id": 3, "timestamp": "2024-01-01T09:59:00", "value": 7},
    {"user_id": 2, "timestamp": "2024-01-01T10:03:00", "value": 20},
    {"user_id": 4, "timestamp": "2024-01-01T10:04:00", "value": 12},
    {"user_id": 3, "timestamp": "2024-01-01T10:05:00", "value": 9},
]


# ============================================================
# ✅ SOLUTION
# ============================================================
def latest_event_per_user(events):
    latest = {}

    for i in events:
        uid = i['user_id']
        ts = i['timestamp']

        # If user_id not seen before or current timestamp is newer, update
        if uid not in latest or ts > latest[uid]['timestamp']:
            latest[uid] = i
    # We only want the latest records in a list, not a dict.
    results = list(latest.values())
    # Optional: Sort results by user_id for consistent output
    results.sort(key=lambda item: item["user_id"])
    return results

print("Output:")
pprint(latest_event_per_user(events))

# --------------------------
# 🧪 QUICK TEST
# --------------------------

result = latest_event_per_user(events)
assert result == expected, f"Expected {expected}, got {result}"
print(f"{GREEN}Test passed!{RESET}")
