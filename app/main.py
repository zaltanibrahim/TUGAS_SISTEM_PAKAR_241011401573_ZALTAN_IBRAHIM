import os
import sys

# Pastikan root proyek terbaca saat dijalankan dari folder mana pun
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from engine.inference_engine import ExpertSystemEngine


def print_header():
    print("=" * 68)
    print("   SISTEM PAKAR IDENTIFIKASI HAMA & PENYAKIT TANAMAN CABAI")
    print("   Metode: Forward Chaining & Certainty Factor")
    print("=" * 68)
    print("Petunjuk: Pilih tingkat keyakinan Anda untuk setiap gejala berikut:")
    print("  [0] Tidak mengalami   (CF = 0.0)")
    print("  [1] Sedikit yakin     (CF = 0.4)")
    print("  [2] Cukup yakin       (CF = 0.6)")
    print("  [3] Yakin             (CF = 0.8)")
    print("  [4] Sangat yakin      (CF = 1.0)")
    print("-" * 68)


def get_valid_choice(prompt: str, scale: dict) -> float:
    """Memvalidasi input pengguna agar hanya menerima angka 0-4."""
    while True:
        choice = input(prompt).strip()
        if not choice:
            print("  [!] Input tidak boleh kosong. Masukkan angka 0 sampai 4.")
            continue
        if choice not in scale:
            print("  [!] Pilihan tidak valid. Masukkan angka 0, 1, 2, 3, atau 4.")
            continue
        return scale[choice]["cf"]


def display_results(results: list):
    print("\n" + "=" * 68)
    print("                      HASIL DIAGNOSIS & PENJELASAN")
    print("=" * 68)

    if not results:
        print("Tidak ada gejala yang dipilih atau tidak ditemukan aturan yang cocok.")
        print("Silakan periksa kembali kondisi fisik tanaman cabai Anda.")
        return

    top = results[0]
    print(f"Kesimpulan Utama : {top['disease_name']} ({top['disease_id']})")
    print(f"Tingkat Keyakinan: {top['percentage']}% (CF = {top['cf_final']})")
    print(f"Saran Penanganan : {top['solution']}")

    print("\n--- RINCIAN PENJELASAN (EXPLANATION FACILITY) ---")
    for idx, res in enumerate(results, start=1):
        print(
            f"\n{idx}. [{res['rule_id']}] {res['disease_name']} -> "
            f"CF Akhir: {res['cf_final']} ({res['percentage']}%)"
        )
        print(
            f"   Gejala Terpenuhi ({len(res['matched_evidences'])}/{res['total_conditions']}):"
        )
        for ev in res["matched_evidences"]:
            print(
                f"   - {ev['symptom_id']}: {ev['symptom_name']} "
                f"[CF Pakar={ev['cf_expert']} x CF User={ev['cf_user']} = {ev['cf_symptom']}]"
            )


def main():
    kb_file = os.path.join(BASE_DIR, "knowledge_base", "rules.json")
    try:
        engine = ExpertSystemEngine(kb_file)
    except Exception as err:
        print(f"[ERROR] Gagal memuat sistem pakar: {err}")
        return

    print_header()
    user_inputs = {}

    for sym_id, sym_desc in engine.symptoms.items():
        cf_val = get_valid_choice(f"[{sym_id}] {sym_desc}? (0-4): ", engine.confidence_scale)
        user_inputs[sym_id] = cf_val

    diagnosis_results = engine.infer(user_inputs)
    display_results(diagnosis_results)


if __name__ == "__main__":
    main()
