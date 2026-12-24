# Contexto do problema

Um hospital universitário quer um sistema de apoio ao diagnóstico para lidar com o volume crescente de pacientes e exames. Nesta fase, o objetivo é criar a base desse sistema com Machine Learning.

## O que vamos resolver

A partir de dados clínicos e de exames de uma pessoa, classificar se ela tem ou não doença cardíaca. É uma classificação binária, com a coluna `HeartDisease` como alvo (1 = com doença, 0 = sem doença).

## Papel do modelo

O modelo é só apoio: pode ajudar a priorizar casos na triagem, mas **o médico sempre tem a palavra final** no diagnóstico.

Os dois tipos de erro têm custos diferentes:

- **Falso negativo:** a pessoa tem a doença e o modelo não aponta. Pode atrasar o tratamento.
- **Falso positivo:** a pessoa não tem a doença e o modelo aponta. Pode gerar exames e preocupação desnecessários.

Essa diferença deve orientar a escolha da métrica principal, que será discutida na etapa de avaliação.
