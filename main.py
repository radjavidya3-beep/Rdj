import urllib.request, urllib.parse, time, json, random
TOKEN="8714923944:AAHpn-1A5thtLstNjIh92jRvKCX-JLrRxic"
CHAT_ID="1923658859"
def kirim(t):
 data=urllib.parse.urlencode({"chat_id":CHAT_ID,"text":t}).encode()
 urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage",data=data),timeout=20)
kirim("🧪 MODE TEST - bot Render nyala! Scan jalan tiap 20 detik")
while True:
 try:
  kw=random.choice(["beras 5kg","minyak goreng","deterjen"])
  url=f"https://shopee.co.id/api/v4/search/search_items?by=relevancy&keyword={urllib.parse.quote(kw)}&limit=20&newest=0&order=desc&page_type=search&version=2"
  req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
  res=json.loads(urllib.request.urlopen(req,timeout=20).read().decode())
  items=res.get("items",[])
  if items:
   d=items[0].get("item_basic",{})
   price=d.get("price",0)/100000
   link=f"https://shopee.co.id/-i.{d.get('shopid')}.{d.get('itemid')}"
   kirim(f"TEST [{kw}] Rp {int(price):,}\n{d.get('name','')[:50]}\n{link}")
 except Exception as e:
  print(e)
 time.sleep(20)
