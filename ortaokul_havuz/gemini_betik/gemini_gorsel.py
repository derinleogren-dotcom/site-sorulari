import os,sys,json,base64,urllib.request
model,promptfile,out=sys.argv[1:4]; aspect=sys.argv[4] if len(sys.argv)>4 else "4:3"
body={"contents":[{"parts":[{"text":open(promptfile).read()}]}],
 "generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":aspect,"imageSize":"2K"}}}
req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
 data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]})
try: d=json.load(urllib.request.urlopen(req,timeout=300))
except urllib.error.HTTPError as e: print(e.code,e.read()[:800].decode()); sys.exit(1)
for p in d["candidates"][0]["content"]["parts"]:
  if "inlineData" in p: open(out,"wb").write(base64.b64decode(p["inlineData"]["data"])); print("saved",out)
  elif "text" in p: print(p["text"][:300])
