vendors = {
        "00:01:97": "Intel",
        "00:0d:bd": "Hewlett-Packard",
        "00:e0:b0": "Cisco Systems",
}

addresses = [
    "00:01:97:d3:dc:01",
    "00:0d:bd:ce:e1:bd",
    "00:e0:b0:b7:81:ea",
]

for address in addresses:
    
    prefix = address [0:8]
    
    if prefix in vendors:
        name = vendors [prefix]
    else:
        name = "okand tillverkare"
        
    print (f"{address} -> {name}")