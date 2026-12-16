# Meu\_Projeto\_Laboratorio



\# Sistema de Laboratório



\## Sobre o projeto



Este projeto consiste em um sistema de atendimento laboratorial desenvolvido em Python. Seu objetivo é receber informações do paciente, verificar resultados de exames laboratoriais com base em limites de referência cadastrados e realizar o cálculo do Índice de Massa Corporal (IMC).



O projeto foi desenvolvido como parte de atividades de aprendizagem em programação Python.



\## Funcionalidades



\- Cadastro do nome e da idade do paciente.

\- Seleção de exames laboratoriais disponíveis.

\- Comparação dos resultados com os limites de referência definidos no programa.

\- Cálculo do Índice de Massa Corporal (IMC).

\- Classificação do IMC.

\- Exibição de mensagens informativas ao usuário.



\## Exames disponíveis



O sistema possui os seguintes exames e respectivos limites máximos cadastrados:



| Exame | Limite de referência utilizado |

|---|---:|

| Glicemia | 99 |

| Colesterol | 190 |

| Triglicérides | 150 |

| TGO | 40 |

| TGP | 41 |



\*\*Observação:\*\* os valores são referências utilizadas no exercício de programação e não substituem a avaliação de um profissional de saúde. Os valores de referência podem variar conforme o laboratório e as condições do paciente.



\## Funcionamento do programa



O programa é executado em etapas:



1\. Solicita o nome e a idade do paciente.

2\. Solicita o exame desejado.

3\. Recebe o resultado numérico do exame.

4\. Verifica se o exame está na lista cadastrada.

5\. Compara o resultado com o limite correspondente.

6\. Solicita a altura e o peso do paciente.

7\. Calcula o IMC utilizando a fórmula:



&#x20;  `IMC = peso / (altura \* altura)`



8\. Apresenta a classificação do IMC e uma mensagem final.



\## Tecnologias utilizadas



\- Python 3

\- Shell Script

\- Git e GitHub

\- Jupyter Notebook



O programa utiliza recursos nativos do Python, não sendo necessária a instalação de bibliotecas externas.



\## Estrutura do projeto



\- `sistema\_laboratorio.py`: código-fonte principal do sistema.

\- `notebook\_sistema\_laboratorio.ipynb`: notebook Jupyter do projeto.

\- `executar\_laboratorio.sh`: script para execução no Linux/Ubuntu.

\- `executar\_laboratorio.bat`: arquivo para execução no Windows.



\## Como executar no Linux/Ubuntu (WSL)



1\. Abra o terminal Ubuntu.

2\. Acesse a pasta do projeto.

3\. Conceda permissão de execução ao script:



```bash

chmod +x executar\_laboratorio.sh

```



4\. Execute o programa:



```bash

./executar\_laboratorio.sh

```



Também é possível executar diretamente pelo Python:



```bash

python3 sistema\_laboratorio.py

```



\## Como executar no Windows



Execute o arquivo `executar\_laboratorio.bat` para iniciar o sistema.



\## Autora



Projeto desenvolvido para fins educacionais e de prática em programação Python.

