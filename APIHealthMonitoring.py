import requests
import time

urls = {
            "https://bnym.appd.com",
            "https://sky.argus.co.uk",
            "https://comcast.healthend.com"

        }

for url in urls:
    try:
        start = time.time()
        response = response.get(url,timeout=5)
        latency = (time.time()-start)*1000

        if response.status_code == 200:
            print(f"{url} HEALTHY - {latency:2f} ms")
        else
            print(f"{url} UNHEALTHY - {RESPONSE.status_code}")
    
    except requests.RequestException as e :
        print(f"{url} FAILED: {e}")


"""

How would you monitor 100 APIs concurrently?

How would you calculate Availability ?

How would you implement retries?

How would you send alerts?

How would you expose metrics to Prometheus?


"""