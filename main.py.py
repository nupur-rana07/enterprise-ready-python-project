from processor import run_parallel
from observer import Observer
from cache import Cache
from logger import log

observer = Observer()
cache = Cache()

data = ["python", "automation", "performance", "architecture"]

cached = cache.get("data")
if not cached:
    result = run_parallel(data)
    cache.set("data", result)
else:
    result = cached

observer.update("Processing Completed")
log("Application Finished")

print("Final Output:", result)
