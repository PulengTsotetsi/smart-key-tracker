keys = ["Main key", "Spare key"]
print(keys)
Key_holder = { 
             "Main key": "Puleng",
             "Spare key": "In Safe"
}
print(Key_holder)
for key, holder in Key_holder.items():
    print(f"{key} is with {holder}")
  keys_out = 0
for holder in Key_holder.values():
    if holder != "In Safe":
        keys_out = keys_out + 1
print(f"keys out: {keys_out}")
Key_holder = { 
    "Main key" : {"pin":23,
"holder_code": "P003" , "holder":
"Puleng", "status": "OUT", "last seen": "STOCKYARD"}, 
        "Spare key": {"pin":24,
"holder_code": "SAFE", "holder": "In Safe", "status": "In Safe", "last seen": "Safe pin 24"} 
}
for key, info in Key_holder.items():
    print(f"{key} - Pin{info['pin']}- {info['status']}- With {info['holder']}- {info['last seen']}")
  from datetime import datetime, timedelta

# We add checkout time
Key_holder = {
    "Main key": {"pin": 23, "holder_code": "P003", "holder": "Puleng", "status": "OUT", "last_seen": "STOCKYARD", "checked_out_at": datetime.now() - timedelta(hours=25)},
    "Spare key": {"pin": 24, "holder_code": "SAFE", "holder": "In Safe", "status": "IN SAFE", "last_seen": "Safe Pin 24", "checked_out_at": None}
}

def check_overdue():
    for key, info in Key_holder.items():
        if info["status"] == "OUT" and info["checked_out_at"]:
            hours_out = (datetime.now() - info["checked_out_at"]).total_seconds() / 3600
            if hours_out > 24:
                print(f"ALERT: {key} is OVERDUE! Out for {int(hours_out)} hours!")
                print(f"Last holder: {info['holder']} - Code: {info['holder_code']}")
                print(f"Last seen: {info['last_seen']} - Pin: {info['pin']}")
                print(f"Status changed to MISPLACED")
                info["status"] = "MISPLACED"
            else:
                print(f"{key} is OK - Out for {int(hours_out)} hours")

check_overdue()
