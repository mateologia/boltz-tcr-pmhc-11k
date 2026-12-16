# Pipeline Boltz-2: Predição Estrutural em Larga Escala de Complexos TCR-pMHC (11.000 Estruturas)

Pipeline de predição estrutural em larga escala via **SLURM** (com isolamento estrito de CPU/GPU e `--use_msa_server`), consolidação de métricas de confiança (`ipTM`, `pTM`, `confidence_score`) e análise ROC-AUC para **11.000 complexos pentaméricos TCR-pMHC** usando **Boltz-2**.

---

## 1. Arquitetura Molecular do Complexo (5 Cadeias — Pentâmero Completo)

Cada complexo TCR-pMHC derivado da tabela original (`gliph_TCRs_8_1.csv`, indexado de `complexo_1` a `complexo_11000`) foi modelado como um pentâmero completo de 5 cadeias:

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
│   ├── sample_input.csv                    # Amostra da tabela consolidada com sequências e métricas
│   ├── complexo_1.yaml                     # Exemplo real de manifesto YAML pentamérico gerado (5 cadeias)
│   └── complexo_2.yaml                     # Segundo exemplo real de manifesto YAML pentamérico gerado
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
├── tabela_piores_resultados_11k.csv        # Subconjunto dos complexos com menor confiança estrutural
├── analise_caracteristicas_complexos.csv   # Tabela cruzada com os metadados originais usada na ROC-AUC
├── comparacao_extremos_11k.csv             # Comparação entre complexos de maior e menor confiança
├── .gitignore                              # Ignora diretórios pesados de saída (.cif, .pdb, msas/)
└── README.md
```

---

## 3. Resultados Principais (Análise ROC-AUC)

![Curva ROC Boltz-2 11k](figures/roc_curve_boltz2_en.png)

---

## 4. Fluxo de Execução Utilizado

### Etapa 1: Geração dos 11.000 Manifestos YAML
Os 11.000 arquivos pentaméricos (`boltz_inputs_all/complexo_1.yaml` até `complexo_11000.yaml`, exemplificados em `examples/`) foram gerados a partir de `gliph_TCRs_8_1.csv`. *(Nota de proveniência: o arquivo `csv_to_boltz.py` foi posteriormente reutilizado na etapa de extração das métricas abaixo.)*

### Etapa 2: Inferência Estrutural Paralela via SLURM
O script `run_boltz_gpu.sh` gerencia a fila de execução utilizando `taskset -c 17-20` e `--use_msa_server` para evitar contenção de threads no nó GPU:
```bash
sbatch run_boltz_gpu.sh
```

### Etapa 3: Consolidação das Métricas Estruturais e Curvas ROC
```bash
# Extrai recursivamente os arquivos confidence_*.json gerados pelo Boltz-2
python csv_to_boltz.py

# Filtra e ordena complexo, ipTM, pTM e confidence_score
bash estatistica_complexos.py

# Gera as curvas ROC-AUC a partir de analise_caracteristicas_complexos.csv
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
