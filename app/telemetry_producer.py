import os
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
