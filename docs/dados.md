# Dados

## Origem

[Heart Failure Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction), publicado por fedesoriano no Kaggle. É a junção de cinco bases: Cleveland, Hungarian, Switzerland, Long Beach VA e Statlog.

O arquivo é `data/raw/heart.csv`, separado por vírgula. Ele não deve ser alterado.

## Conteúdo

São 918 linhas, 11 variáveis e o alvo `HeartDisease`: 508 pessoas com doença (55%) e 410 sem (45%).

| Variável | Tipo | Significado |
| --- | --- | --- |
| `Age` | numérica | Idade, em anos |
| `Sex` | categórica | Sexo (M, F) |
| `ChestPainType` | categórica | Tipo de dor no peito (TA: angina típica, ATA: angina atípica, NAP: dor não anginosa, ASY: assintomático) |
| `RestingBP` | numérica | Pressão arterial em repouso, em mm Hg |
| `Cholesterol` | numérica | Colesterol sérico, em mg/dl |
| `FastingBS` | numérica (0 ou 1) | 1 se a glicemia em jejum é maior que 120 mg/dl |
| `RestingECG` | categórica | Eletrocardiograma em repouso (Normal, ST: anormalidade na onda ST-T, LVH: hipertrofia ventricular esquerda) |
| `MaxHR` | numérica | Frequência cardíaca máxima atingida |
| `ExerciseAngina` | categórica | Angina induzida por exercício (Y, N) |
| `Oldpeak` | numérica | Depressão do segmento ST |
| `ST_Slope` | categórica | Inclinação do segmento ST no pico do exercício (Up, Flat, Down) |

## Problemas a tratar

- **`Cholesterol` igual a 0 em 172 linhas (19%).** São ausentes disfarçados. Nessas linhas, 88% das pessoas têm doença, contra 48% nas demais. Sem cuidado, o modelo pode aprender que "colesterol 0 = doente", o que reflete a coleta dos dados e não a saúde da pessoa.
- **`RestingBP` igual a 0 em 1 linha.** É um valor impossível.

## Pontos só para documentar

- **`Oldpeak` negativo em 13 linhas** e **`Cholesterol` acima de 400 em 13 linhas:** são valores possíveis.
- **Sem linhas duplicadas** e sem ausentes explícitos.
- **Não há coluna com o hospital de origem.** Por isso, não dá para medir se o desempenho muda entre hospitais nem se a origem explica parte dos padrões, como o colesterol 0.
