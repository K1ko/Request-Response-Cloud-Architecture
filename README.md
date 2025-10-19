# Request-Response — README

Krátky návod, ako poslať objednávku na lokálny server.

## Požiadavky
- bežiaci server na http://localhost:5000
- PowerShell alebo curl (alebo iný HTTP klient)

## Príklad realizácia

Spustite si každý python kód na samostatnom termináli a na ďalšom spustite tento príkaz:

PowerShell (jednoradkový):
```powershell
Invoke-WebRequest -Uri "http://localhost:5000/orders" -Method POST -ContentType "application/json" -Body '{"user":"Stefan","items":[{"name":"Book","quantity":2,"price":3},{"name":"Accessory","quantity":5,"price":10}]}'
```

Tieto som neskúšal môžete skúsiť:

PowerShell (pre prehľadnosť, multi-line s here-string):
```powershell
$body = @'
{
    "user": "Stefan",
    "items": [
        { "name": "Book", "quantity": 2, "price": 3 },
        { "name": "Accessory", "quantity": 5, "price": 10 }
    ]
}
'@

Invoke-WebRequest -Uri "http://localhost:5000/orders" -Method POST -ContentType "application/json" -Body $body
```

curl:
```bash
curl -X POST http://localhost:5000/orders \
    -H "Content-Type: application/json" \
    -d '{"user":"Stefan","items":[{"name":"Book","quantity":2,"price":3},{"name":"Accessory","quantity":5,"price":10}]}'
```

## Poznámky
- Upravte JSON podľa potrieb (user, položky, množstvá, ceny).
- Skontrolujte odpoveď servera a logy, ak žiadanka neprejde.
- Ak používate iný port, zmeňte URL.