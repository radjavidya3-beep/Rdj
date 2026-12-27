import urllib.request, urllib.parse, time, json, random
TOKEN = "8714923944:AAHpn-1A5thtLstNjIh92jRvKCX-JLrRxic"
CHAT_ID = "1923658859"

def kirim(t):
    data = urllib.parse.urlencode({"chat_id":CHAT_ID,"text":t}).encode()
    urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data), timeout=20)

kirim("🧪 MODE TEST - bakal kirim 1 link termurah tiap scan")

while True:
    kw = random.choice(["beras 5kg","minyak goreng","deterjen"])
    try:
        url = f"https://shopee.co.id/api/v4/search/search_items?by=relevancy&keyword={urllib.parse.quote(kw)}&limit=20&version=2"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        res = json.loads(urllib.request.urlopen(req, timeout=20).read().decode())
        items = res.get("items", [])
        if not items:
            kirim(f"⚠️ API Shopee kosong untuk {kw} - kemungkinan ke-block")
            time.sleep(20)
            continue
        
        # ambil termurah aja buat test
        cheapest = min(items, key=lambda x: x.get("item_basic",{}).get("price",999999999))
        d = cheapest.get("item_basic",{})
        price = d.get("price",0)/100000
        link = f"https://shopee.co.id/-i.{d.get('shopid')}.{d.get('itemid')}"
        kirim(f"TEST [{kw}] termurah Rp {int(price):,}\n{d.get('name')[:60]}\n{link}")
        
    except Exception as e:
        kirim(f"Error test: {e}")
    time.sleep(30)
