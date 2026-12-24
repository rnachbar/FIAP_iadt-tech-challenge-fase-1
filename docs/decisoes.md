# Decisões tomadas

| Decisão | Motivo |
| --- | --- |
| Usar a base "Heart Failure Prediction Dataset" | É pública, tabular e tem alvo binário, como pede o enunciado |
| Tratar o problema como presença de doença cardíaca | Apesar do nome da base, é isso que a coluna `HeartDisease` indica |
| Não fazer o extra com imagem (CNN) | A base escolhida não tem imagens |
| Manter `data/raw` somente leitura | Preserva os dados originais; todo tratamento é feito por código |
| Fazer todo o tratamento em um `Pipeline` do scikit-learn, aprendido só no treino | Evita vazamento de dados da validação e do teste |
| Definir a semente aleatória (`random_state`) | Permite reproduzir os resultados |
| Fixar as versões das dependências diretas e usar Docker | Todo o grupo roda o projeto com as mesmas versões principais |

## Em aberto

Serão decididos nas próximas etapas:

- como tratar o colesterol e a pressão iguais a 0 (ver [dados](dados.md));
- quais modelos comparar;
- as proporções de treino, validação e teste;
- a métrica principal.
