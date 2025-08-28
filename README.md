# aiqr

**QR Code Generator for use with Controlnet QR Code Monster model**. 
https://civitai.com/models/111006

uses 16px box size, highest error correction, and a separate gray border around the qr code as recommended by the model

```
usage: aiqr.py [-h] [-b BORDER_LAYERS] data filename

positional arguments:
  data                  the data
  filename              filename for output png

options:
  -h, --help            show this help message and exit
  -b BORDER_LAYERS, --border_layers BORDER_LAYERS
```

border layers determines how many 16px layers of gray border go around the qr code. default 4


wifi qr data format:
`WIFI:T:WPA;S:SSID_HERE;P:PASSWORD_HERE;;`