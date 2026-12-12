from unittest import TestCase
from hitung import harga, stok


class TestHitung(TestCase):
    def test_harga(self):
        self.assertEqual(harga(4,150000,110000,20000,0,0)['kontribusi'],140000)

    def test_batas(self):
        for fee in ('0.05','0.12','0'):
            args=(100000,25000,fee,100000)
            m=harga(5,0,*args)['minimum_per_kg']
            self.assertTrue(harga(5,m,*args)['lolos_target'])
            self.assertFalse(harga(5,m-1,*args)['lolos_target'])

    def test_alokasi(self):
        self.assertEqual(stok(8,3,6,4,1,0,.8)['green_kg_sebelum_MOQ'],5)

    def test_tanpa_yield(self):
        self.assertEqual(stok(8,3,6,4,1,0)['green_kg_sebelum_MOQ'],'perlu yield aktual')

    def test_cukup(self):
        self.assertEqual(stok(1,0,2,0,0,0)['green_kg_sebelum_MOQ'],0)

    def test_invalid(self):
        for q,r in [(0,0),(1,1),(2,-1),('NaN',0)]:
            with self.assertRaises(ValueError): harga(q,1,1,0,r,0)
        for args in [(8,3,6,2,1,0,.8),(8,3,6,7,1,0,.8),(8,3,6,4,1,0,80)]:
            with self.assertRaises(ValueError): stok(*args)
