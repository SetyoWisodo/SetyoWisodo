"""Kalkulator lokal opsional. Uang Rp, berat kg, proporsi 0–1. Tanpa akses akun."""
from decimal import Decimal as D, ROUND_CEILING
import argparse


def nonnegative(*args):
    values = [D(str(x)) for x in args]
    if not all(x.is_finite() and x >= 0 for x in values):
        raise ValueError('Masukkan angka terbatas dan tidak negatif.')
    return values


def harga(kg, harga_kg, hpp_kg, biaya_order, fee, target):
    q, p, c, f, r, t = nonnegative(kg, harga_kg, hpp_kg, biaya_order, fee, target)
    if not q or r >= 1:
        raise ValueError('kg harus positif dan fee < 1 (5% = 0.05).')
    minimum = ((q*c+f+t)/(q*(1-r))).to_integral_value(rounding=ROUND_CEILING)
    k = q*(p*(1-r)-c)-f
    return {'subtotal':q*p, 'kontribusi':k, 'minimum_per_kg':minimum, 'lolos_target':k>=t}


def stok(pasti, alokasi, layak, reservasi, akhir, sampel, hasil=None):
    p,a,l,r,t,s = nonnegative(pasti, alokasi, layak, reservasi, akhir, sampel)
    if a>p or a>r or r>l:
        raise ValueError('Rekonsiliasi: alokasi harus termasuk reservasi dan tidak melebihi pesanan; reservasi tidak melebihi stok layak.')
    y = None if hasil is None else nonnegative(hasil)[0]
    if y is not None and not 0<y<=1:
        raise ValueError('Yield harus > 0 dan <= 1 (80% = 0.8).')
    kebutuhan = max(D(0), p-a+t+s-(l-r))
    green = D(0) if not kebutuhan else (kebutuhan/y if y else 'perlu yield aktual')
    return {'sisa_order_kg':p-a, 'bebas_kg':l-r, 'kebutuhan_jadi_kg':kebutuhan, 'green_kg_sebelum_MOQ':green}


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(required=True)
    for func, fields in [(harga,'kg harga_kg hpp_kg biaya_order fee target'),(stok,'pasti alokasi layak reservasi akhir sampel hasil')]:
        cmd=commands.add_parser(func.__name__)
        for field in fields.split():
            cmd.add_argument(field, type=D, nargs='?' if field=='hasil' else None)
        cmd.set_defaults(func=func)
    args=vars(parser.parse_args()); func=args.pop('func')
    try:
        for key,value in func(**args).items(): print(f'{key}: {value}')
    except ValueError as err:
        parser.error(str(err))
