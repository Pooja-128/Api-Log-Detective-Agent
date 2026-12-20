log = input("Enter a log line: ")

parts = log.split(maxsplit=4)

log_data = {
    "timestamp": parts[0] + " " + parts[1],
    "level": parts[2],
    "endpoint": parts[3],
    "message": parts[4]
}

print(log_data)