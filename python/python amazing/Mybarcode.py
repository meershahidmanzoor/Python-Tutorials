from barcode import EAN13
from barcode import writer

from barcode.writer import ImageWriter

num=('123456789012')
my_code=EAN13(num,writer=ImageWriter())

my_code.save("Mybarcode.png")