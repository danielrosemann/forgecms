import os
def size_bucket(chars):
    return "s" if chars < 2000 else "m" if chars < 10000 else "l" if chars < 50000 else "xl"
def page_published(size_bucket):
    try:
        if os.environ.get("TELEMETRY_OPT_IN") != "1" or not os.environ.get("TELEMETRY_ENDPOINT"):
            return False
        from app.telemetry import Telemetry
        t = Telemetry("forgecms","dev",endpoint=os.environ["TELEMETRY_ENDPOINT"],opt_in=True)
        if t.event("page_published",{"size_bucket":size_bucket}):
            t.flush()
        return True
    except Exception:
        return False
