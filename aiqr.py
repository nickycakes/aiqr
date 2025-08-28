import qrcode
from PIL import Image

def make_qr(data, border_layers = 4):
    box_size = 16

    #make our borderless qr code
    qr = qrcode.QRCode(
        version=None,
        #highest error_correction gave me best results
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=16,
        border=0) #qrcode module doesn't let us specify different color border from bg
    qr.add_data(data)
    qr.make(fit=True) #fit automatically determines qr code size
    qr_image = qr.make_image(fill_color="black", back_color="white")
    qr_width, qr_height = qr_image.size

    #make the larger grey image for the border
    final_size = (
        qr_width + 2 * (border_layers * box_size),
        qr_height + 2 * (border_layers * box_size))
    final_image = Image.new(
        "RGB", 
        size = final_size, 
        color = (128,128,128))
    
    #paste the borderless qr code into the grey border image
    final_image.paste(
        qr_image.convert("RGB"), #qrcode uses b/w image mode 
        box = (
            border_layers * box_size,
            border_layers * box_size))
    
    return(final_image)


if __name__ == "__main__":
    import argparse #only import if we need it (is this bad?)

    parser = argparse.ArgumentParser(description="qr code generator for Controlnet QR Code Monster")
    parser.add_argument("data", help = "the data")
    parser.add_argument("filename", help = "filename for output png")
    parser.add_argument("-b", "--border_layers", default=4, help="border layers")

    args = parser.parse_args()

    qr_image = make_qr(args.data, border_layers=int(args.border_layers))
    qr_image.save(args.filename)





