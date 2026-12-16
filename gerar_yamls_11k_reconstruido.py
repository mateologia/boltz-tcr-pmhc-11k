cat << 'EOF' > ~/boltz2-tcr-pipeline/repos/boltz-tcr-pmhc-11k/gerar_yamls_11k_reconstruido.py
"""
Reconstrucao fiel do script que gerou os 11.000 manifestos YAML pentamericos
(boltz_inputs_all/complexo_1.yaml ... complexo_11000.yaml) a partir da tabela
gliph_TCRs_8_1.csv e verificada byte a byte contra complexo_1.yaml e complexo_2.yaml.

Nota: O arquivo original csv_to_boltz.py foi posteriormente reutilizado
para a etapa de extracao dos JSONs de confianca (boltz_todas_estatisticas.csv).
"""

import os
import pandas as pd

CSV_PATH = "gliph_TCRs_8_1.csv"
OUTPUT_DIR = "boltz_inputs_all"

# Dominio constante alpha3 exato (93 aa) e beta2-microglobulina (99 aa)
# verificados diretamente nos manifestos reais complexo_1.yaml e complexo_2.yaml
ALPHA3_CANONICAL = (
    "RTDPPKTHMTHHPISDHEATLRCWALGFYPAEITLTWQRDGEDQTQDTELVETRPAGDGTFQKWAAVVVPSGQEQRYTCHVQHEGLPKPLTLR"
)
BETA2M_CANONICAL = (
    "IQRTPKIQVYSRHPAENGKSNFLNCYVSGFHPSDIEVDLLKNGERIEKVEHSDLSFSKDWSFYLLYYTEFTPTEKDEYACRVNHVTLSQPKIVKWDRDM"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(CSV_PATH)
total = len(df)
print(f"Lendo {total} complexos de {CSV_PATH}...")

for idx, row in df.iterrows():
    complexo_id = f"complexo_{idx + 1}"
    yaml_path = os.path.join(OUTPUT_DIR, f"{complexo_id}.yaml")

    mhc_seq = str(row["MHC_seq"]).strip()
    # Anexa o dominio constante alpha3 (93 aa) quando MHC_seq contem apenas alpha1/alpha2 (179-180 aa)
    if len(mhc_seq) < 220:
        mhc_full = mhc_seq + ALPHA3_CANONICAL
    else:
        mhc_full = mhc_seq

    pep_seq = str(row["peptide"]).strip()
    tcra_seq = str(row["TCR_A_full_variable_seq"]).strip()
    tcrb_seq = str(row["TCR_B_full_variable_seq"]).strip()

    yaml_content = f"""version: 1
sequences:
  - protein:
      id: A
      sequence: {mhc_full}
  - protein:
      id: B
      sequence: {BETA2M_CANONICAL}
  - protein:
      id: C
      sequence: {pep_seq}
  - protein:
      id: D
      sequence: {tcra_seq}
  - protein:
      id: E
      sequence: {tcrb_seq}
"""

    with open(yaml_path, "w") as f:
        f.write(yaml_content)

    if (idx + 1) % 2000 == 0 or (idx + 1) == total:
        print(f"Gerados {idx + 1}/{total} arquivos YAML...")

print(f"Concluido! Manifestos salvos em '{OUTPUT_DIR}/'.")
EOF

