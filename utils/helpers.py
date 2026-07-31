"""Helper functions"""
def format_date(timestamp):
    try:
        from datetime import datetime
        return datetime.fromisoformat(timestamp).strftime("%d.%m.%Y")
    except:
        return str(timestamp)

