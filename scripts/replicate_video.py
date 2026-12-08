#!/usr/bin/env python3
"""Generate an original AI video via a configured Replicate model.
Requires REPLICATE_API_TOKEN. Model must accept a 'prompt' input and return video URL.
"""
import json, os, sys, time, urllib.request, urllib.error
token=os.environ.get("REPLICATE_API_TOKEN")
model=os.environ.get("REPLICATE_MODEL","")
prompt=os.environ.get("VIDEO_PROMPT","")
if not token or not model or not prompt:
    sys.exit("Missing REPLICATE_API_TOKEN, REPLICATE_MODEL or VIDEO_PROMPT")
if "/" not in model or len(model.split("/"))!=2:
    sys.exit("REPLICATE_MODEL must be owner/model")
base="https://api.replicate.com/v1"
headers={"Authorization":f"Bearer {token}","Content-Type":"application/json","Prefer":"wait=60"}
def call(url,method="GET",data=None):
    req=urllib.request.Request(url,data=json.dumps(data).encode() if data is not None else None,headers=headers,method=method)
    with urllib.request.urlopen(req,timeout=120) as response:
        return json.load(response)
prediction=call(f"{base}/models/{model}/predictions","POST",{"input":{"prompt":prompt}})
print("Prediction submitted:",prediction.get("id"),flush=True)
for _ in range(90):
    status=prediction.get("status")
    if status in ("succeeded","failed","canceled"):break
    time.sleep(10)
    prediction=call(prediction["urls"]["get"])
if prediction.get("status")!="succeeded":
    sys.exit("Generation did not succeed: "+str(prediction.get("error") or prediction.get("status")))
output=prediction.get("output")
if isinstance(output,list):output=next((v for v in output if isinstance(v,str) and v.startswith("https://")),None)
if isinstance(output,dict):output=output.get("video") or output.get("url")
if not isinstance(output,str) or not output.startswith("https://"):
    sys.exit("Model returned an unsupported output shape; check model documentation")
os.makedirs("output",exist_ok=True)
req=urllib.request.Request(output,headers={"User-Agent":"Anime247Studio/1.0"})
with urllib.request.urlopen(req,timeout=120) as response,open("output/ai_raw.mp4","wb") as dest:
    while True:
        chunk=response.read(1024*1024)
        if not chunk:break
        dest.write(chunk)
print("Downloaded AI video to output/ai_raw.mp4")
