# Pipeline Boltz-2: Predição Estrutural em Larga Escala de Complexos TCR-pMHC (11.000 Estruturas)

Pipeline automatizado para geração de manifestos YAML pentaméricos, inferência estrutural paralela via **SLURM** (com isolamento estrito de CPU/GPU e `use_msa_server`), consolidação de métricas de confiança (`ipTM`, `pTM`, `confidence_score`) e análise ROC-AUC para **11.000 complexos TCR-pMHC** usando **Boltz-2**.

---

## 1. Arquitetura Molecular do Complexo (5 Cadeias — Pentâmero Completo)

Cada complexo TCR-pMHC é modelado como um pentâmero completo para preservar a geometria nativa da fenda de apresentação antigênica e o suporte da $\beta_2$-microglobulina:

| Cadeia | Componente | Tamanho | Descrição Estrutural |
| :---: | :--- | :---: | :--- |
| **A** | **MHC Classe I (Pesada)** | ~273 aa | Domínios da fenda ($\alpha_1 + \alpha_2$, ~180 aa) fusionados ao domínio constante $\alpha_3$ (93 aa) |
| **B** | **$\beta_2$-Microglobulina ($\beta_2\text{M}$)** | 99 aa | Cadeia leve estabilizadora do complexo MHC-I |
| **C** | **Peptídeo Antigênico** | 8–11 aa | Epítopo apresentado na fenda do MHC |
| **D** | **TCR $\alpha$** | ~110–120 aa | Domínio variável completo da cadeia alfa ($\text{V}\alpha\text{-J}\alpha$) |
| **E** | **TCR $\beta$** | ~115–125 aa | Domínio variável completo da cadeia beta ($\text{V}\beta\text{-D}\beta\text{-J}\beta$) |

---

## 2. Estrutura do Repositório

```text
boltz-tcr-pmhc-11k/
├── examples/
│   ├── sample_input.csv                    # Exemplo de entrada com sequências e rótulo experimental
│   └── complex_0001.yaml                   # Exemplo real de manifesto YAML pentamérico (5 cadeias)
├── scripts/
│   └── plot_roc_boltz.R                    # Cálculo de curvas ROC-AUC (ipTM, pTM e Confidence Score)
├── figures/
│   ├── roc_curve_boltz2_en.png             # Curva ROC global (versão em inglês)
│   └── roc_curve_boltz2_R.png              # Curva ROC global (saída direta do script R)
├── run_boltz_gpu.sh                        # Script SLURM com GPU dedicada e afinidade de CPU (taskset)
├── csv_to_boltz.py                         # Varredura recursiva dos JSONs de confiança e exportação CSV
├── estatistica_complexos.py                # Filtragem e ranqueamento das métricas principais (ipTM, pTM, confidence)
├── boltz_todas_estatisticas.csv            # Tabela bruta consolidada com todas as métricas extraídas
├── tabela_confiabilidade_11k.csv           # Tabela filtrada e ordenada por confiabilidade estrutural
├── analise_caracteristicas_complexos.csv   # Tabela anotada utilizada na análise ROC-AUC
├── comparacao_extremos_11k.csv             # Comparação entre complexos de maior e menor confiança
├── .gitignore                              # Ignora diretórios pesados de saída (.cif, .pdb, msas/)
└── README.md
```

---

## 3. Resultados Principais (Análise ROC-AUC)

![Curva ROC Boltz-2 11k](figures/roc_curve_boltz2_en.png)

---

## 4. Fluxo de Execução Utilizado

### Etapa 1: Inferência Estrutural Paralela via SLURM
O script `run_boltz_gpu.sh` executa a predição em lote com `taskset -c 17-20` e `--use_msa_server` para evitar contenção de threads no nó GPU:
```bash
sbatch run_boltz_gpu.sh
```

### Etapa 2: Consolidação e Ranqueamento das Métricas Estruturais
```bash
# Extrai recursivamente os JSONs de confiança gerados pelo Boltz-2
python csv_to_boltz.py

# Filtra e ordena complexo, ipTM, pTM e confidence_score
bash estatistica_complexos.py
```

### Etapa 3: Geração das Curvas ROC-AUC (R $\ge$ 4.2)
Executado a partir da raiz do repositório:
```bash
Rscript scripts/plot_roc_boltz.R
```

---

## 5. Série de Repositórios Boltz-2 TCR-pMHC

1. **Instalação & Primeiro Teste (Lisozima):** [`mateologia/boltz2-guide`](https://github.com/mateologia/boltz2-guide)
2. **Protótipo Pentamérico & Domínio $\alpha_3$ (5 Complexos):** [`mateologia/Boltz-2-protein-modeling-guide`](https://github.com/mateologia/Boltz-2-protein-modeling-guide)
3. **Dataset Immunity — Com MSA (1.782 Complexos):** [`mateologia/boltz-tcr-pmhc-immunity-with-msa`](https://github.com/mateologia/boltz-tcr-pmhc-immunity-with-msa)
4. **Dataset Immunity — Sem MSA (1.782 Complexos):** [`mateologia/boltz-tcr-pmhc-immunity-no-msa`](https://github.com/mateologia/boltz-tcr-pmhc-immunity-no-msa)
5. **Benchmark IMMREP2025 (10.000 Complexos):** [`mateologia/boltz-tcr-pmhc-immrep2025-10k`](https://github.com/mateologia/boltz-tcr-pmhc-immrep2025-10k)
6. **Pipeline SLURM / GPU em Larga Escala (11.000 Complexos):** `mateologia/boltz-tcr-pmhc-11k` *(este repositório)*
