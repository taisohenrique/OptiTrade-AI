# OptiTrade AI

> **Sistema Inteligente de Automação e Análise Operacional para o Mercado Financeiro**

O **OptiTrade AI** é um software de automação algorítmica desenvolvido em **Python**. Ele foi projetado para atuar no mercado de opções binárias, integrando-se diretamente com a plataforma IQ Option. O sistema realiza análises de mercado baseadas em probabilidade (Estratégia MHI), cataloga padrões e executa ordens de forma 100% autônoma dentro de horários pré-definidos.

## Principais Funcionalidades

* **Análise Probabilística (MHI):** O módulo `catalogador.py` mapeia os ciclos do mercado e identifica as melhores janelas de oportunidade baseadas em estatística.
* **Execução Automatizada:** O `bot.py` gerencia o fluxo de trabalho, conectando-se à corretora e executando as entradas nos momentos exatos estipulados pelo algoritmo.
* **Gestão de Risco e Configuração:** Todo o controle de capital, horários de operação e parâmetros da estratégia são centralizados e facilmente ajustáveis via `config.txt`.
* **Integração de API:** Consumo direto dos websockets e APIs da corretora utilizando a biblioteca `iqoptionapi` modificada/integrada para alta velocidade de resposta.

## Estrutura do Projeto

O repositório está organizado de forma modular para separar a lógica de negociação, a análise de dados e a comunicação com o servidor:

```bash
OptiTrade-AI/
├── bot.py             # Engine principal de execução e gerenciamento de ordens
├── catalogador.py     # Algoritmo de raspagem e análise de padrões MHI
├── config.txt         # Arquivo de parametrização (Stop Loss, Take Profit, Horários)
└── iqoptionapi/       # Wrapper de comunicação direta com a plataforma de trade

## Tecnologias Utilizadas
Linguagem: Python3

Conceitos Aplicados: Trading Algorítmico, Análise de Dados, Programação Orientada a Eventos, Automação de Processos.

Como Executar
Clone este repositório para a sua máquina local:

Bash
git clone [https://github.com/taisohenrique/OptiTrade-AI.git](https://github.com/taisohenrique/OptiTrade-AI.git)

Instale as dependências necessárias

Bash
pip install -r requirements.txt
Edite o arquivo config.txt com seus parâmetros de gerenciamento de risco e horários de entrada.

Execute o bot:

Bash
python bot.py
#####################################################################
## DOCUMENTAÇÃO DA API ESSENCIAL PARA O BOT FUNCIONAR ##
https://github.com/iqoptionapi/iqoptionapi
#####################################################################
⚠️ Aviso Legal (Disclaimer)
Este é um projeto de natureza educacional e de pesquisa em desenvolvimento de software e automação. O uso deste algoritmo em contas reais envolve risco de perda de capital. O autor não se responsabiliza por eventuais perdas financeiras decorrentes do uso do software.

Desenvolvido por Tássio Henrique
