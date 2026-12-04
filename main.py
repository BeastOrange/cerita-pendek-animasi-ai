from pathlib import Path

STORY = (
    "Di ujung dermaga kayu yang berderit, Ratna menggenggam botol kaca berisi "
    "kunang-kunang yang cahayanya kian meredup. Ia ingin menuntun perahu ayahnya "
    "yang pulang melaut tanpa pelita, melewati karang hitam di mulut teluk. "
    "Ombak dingin memecah di tiang dermaga, memercikkan air asin ke jas hujan "
    "kuningnya yang kebesaran. Gerimis turun, kabut abu-abu menelan cakrawala, "
    "dan kini tinggal dua kunang-kunang tersisa di dasar botol. Ratna berlutut "
    "di papan basah, mencabut tutup gabus dengan jari gemetar, lalu mengangkat "
    "botol itu setinggi bahunya. Pendar hijau lembut memantul di air gelap, "
    "tetapi terlalu redup untuk menembus kabut. Ratna memejamkan mata saat "
    "sebutir air matanya jatuh ke laut. Tiba-tiba, ratusan kunang-kunang "
    "terbang keluar dari rimbun bakau di belakangnya, berputar mengelilingi "
    "botol terbuka itu hingga membentuk suar emas hidup di atas dermaga. Dari "
    "balik kabut, bunyi dayung membelah air perlahan mendekat."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
