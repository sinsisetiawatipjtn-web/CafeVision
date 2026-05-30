import pandas as pd
import numpy as np

def generate_dataset(n=200):

    kategori_lokasi = {

        "Premium": [
            "CBD Downtown",
            "Business Park",
            "Mall Center",
            "Airport Hub",
            "Financial District",
            "Area Kampus Elite"
        ],

        "Standard": [
            "Komplek Perumahan",
            "Pasar Modern",
            "Area Sekolah",
            "Ruko Komersial",
            "Pusat Kuliner",
            "Dekat Stasiun"
        ],

        "Low Potential": [
            "Pinggiran Kota",
            "Daerah Industri",
            "Perkebunan",
            "Terminal Lama",
            "Area Gudang",
            "Daerah Sepi"
        ]
    }

    rows = []

    for i in range(n):

        tipe = np.random.choice(
            ["Premium", "Standard", "Low Potential"],
            p=[0.3, 0.5, 0.2]
        )

        nama_lokasi = (
            np.random.choice(
                kategori_lokasi[tipe]
            )
            + f" {i+1}"
        )

        if tipe == "Premium":

            kepadatan = np.random.randint(
                9000, 15000
            )

            traffic = np.random.randint(
                9000, 15000
            )

            kompetitor = np.random.randint(
                8, 25
            )

            sewa = np.random.randint(
                18, 30
            )

            daya_beli = np.random.uniform(
                8, 10
            )

        elif tipe == "Standard":

            kepadatan = np.random.randint(
                5000, 10000
            )

            traffic = np.random.randint(
                4000, 9000
            )

            kompetitor = np.random.randint(
                4, 15
            )

            sewa = np.random.randint(
                10, 20
            )

            daya_beli = np.random.uniform(
                5, 8
            )

        else:

            kepadatan = np.random.randint(
                2000, 6000
            )

            traffic = np.random.randint(
                1000, 5000
            )

            kompetitor = np.random.randint(
                1, 10
            )

            sewa = np.random.randint(
                5, 15
            )

            daya_beli = np.random.uniform(
                3, 6
            )

        noise = np.random.normal(
            0,
            10
        )

        profit = (

            (traffic * 0.006)

            +

            (daya_beli * 12)

            +

            (kepadatan * 0.002)

            -

            (kompetitor * 3)

            -

            (sewa * 2)

            +

            noise

        )

        status = np.random.choice(
            ["Berhasil", "Gagal"],
            p=[
                min(
                    max(
                        profit / 100,
                        0.1
                    ),
                    0.9
                ),
                1 - min(
                    max(
                        profit / 100,
                        0.1
                    ),
                    0.9
                )
            ]
        )

        rows.append({

            "Lokasi": nama_lokasi,

            "Kategori_Lokasi": tipe,

            "Kepadatan_Penduduk": kepadatan,

            "Traffic_Harian": traffic,

            "Jumlah_Kompetitor": kompetitor,

            "Harga_Sewa": sewa,

            "Daya_Beli": round(
                daya_beli,
                2
            ),

            "Profit_Bulanan": round(
                profit,
                2
            ),

            "Status_Cabang": status
        })

    return pd.DataFrame(rows)