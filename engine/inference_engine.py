import json
from pathlib import Path
from typing import Dict, List, Any


class ExpertSystemEngine:
    def __init__(self, kb_path: str):
        self.kb_data = self._load_knowledge_base(kb_path)
        self.symptoms: Dict[str, str] = self.kb_data["symptoms"]
        self.rules: List[Dict[str, Any]] = self.kb_data["rules"]
        self.confidence_scale: Dict[str, Any] = self.kb_data["confidence_scale"]

    def _load_knowledge_base(self, kb_path: str) -> Dict[str, Any]:
        path = Path(kb_path)
        if not path.exists():
            raise FileNotFoundError(f"File basis pengetahuan tidak ditemukan: {kb_path}")
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def _combine_cf(cf1: float, cf2: float) -> float:
        """Menggabungkan dua nilai Certainty Factor positif secara sekuensial."""
        return cf1 + cf2 * (1.0 - cf1)

    def infer(self, user_inputs: Dict[str, float]) -> List[Dict[str, Any]]:
        """
        Menjalankan inferensi Forward Chaining dengan perhitungan Certainty Factor.
        :param user_inputs: dict berisi {symptom_id: cf_user}
        :return: list hasil diagnosis terurut dari CF tertinggi ke terendah
        """
        results = []

        for rule in self.rules:
            matched_evidences = []
            cf_combined = 0.0

            # Evaluasi setiap kondisi gejala dalam aturan (Forward Chaining)
            for condition in rule["conditions"]:
                sym_id = condition["symptom_id"]
                cf_expert = condition["cf_expert"]
                cf_user = user_inputs.get(sym_id, 0.0)

                if cf_user > 0.0:
                    cf_symptom = round(cf_expert * cf_user, 4)
                    if not matched_evidences:
                        cf_combined = cf_symptom
                    else:
                        cf_combined = self._combine_cf(cf_combined, cf_symptom)

                    matched_evidences.append({
                        "symptom_id": sym_id,
                        "symptom_name": self.symptoms.get(sym_id, sym_id),
                        "cf_expert": cf_expert,
                        "cf_user": cf_user,
                        "cf_symptom": cf_symptom
                    })

            # Aturan aktif (fired) jika minimal satu gejala terpenuhi
            if matched_evidences:
                cf_final = round(cf_combined, 4)
                results.append({
                    "rule_id": rule["rule_id"],
                    "disease_id": rule["disease_id"],
                    "disease_name": rule["disease_name"],
                    "cf_final": cf_final,
                    "percentage": round(cf_final * 100, 2),
                    "matched_evidences": matched_evidences,
                    "total_conditions": len(rule["conditions"]),
                    "solution": rule["solution"]
                })

        # Urutkan dari persentase keyakinan tertinggi
        results.sort(key=lambda item: item["cf_final"], reverse=True)
        return results
