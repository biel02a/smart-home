# Casa Inteligente

Simulador de automação residencial em Python. Você cadastra lâmpadas, ar-condicionado, sensores e um assistente virtual e controla tudo pela interface gráfica. Também há um menu de terminal, com as funções básicas.

![Painel da Casa Inteligente com seis dispositivos fictícios](docs/interface-inicio.png)

![Página de climatização, com temperatura e temporizador do ar-condicionado](docs/interface-climatizacao.png)

As telas são do próprio programa, com dispositivos fictícios.

## O que a interface faz

- Cadastra, organiza por cômodo e remove dispositivos.
- Liga, desliga e muda o estado de cada um: cor da lâmpada, temperatura e temporizador do ar-condicionado, presença e temperatura dos sensores.
- Aceita comandos por texto ou voz, como "Alexa, ligar Lâmpada da Sala".
- Guarda os dispositivos, os cômodos e o histórico de atividades no computador.
- Tem tema claro e escuro.

Os dispositivos e o Wi-Fi são simulados. O programa não controla aparelhos de verdade nem se conecta à Alexa.

## Como executar

Requer Python 3.10 ou superior. No Windows, pelo PowerShell, na pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python interface.py
```

O menu de terminal cadastra, lista, liga, desliga e ajusta dispositivos. Ele não precisa de biblioteca extra:

```bash
python main.py
```

Para rodar os testes:

```bash
python -m unittest discover -s tests -v
```

## Demonstração do núcleo

![Cadastro, mudança de estado e reabertura de uma lâmpada fictícia pelo código Python](docs/demo.gif)

O estado de uma lâmpada continua salvo depois de fechar e abrir o programa.

## Estrutura

- `CasaInteligente.py`: classes, dispositivos e persistência.
- `interface.py`: interface gráfica em CustomTkinter.
- `main.py`: menu de terminal.
- `tests/test_smoke.py`: testes do núcleo.
- `docs/`: imagens deste README.

O projeto pratica orientação a objetos: classes abstratas, herança múltipla, encapsulamento e polimorfismo.

## Limitações

- O comando de voz usa o reconhecimento do Google. Ele precisa de microfone e internet, e o áudio é enviado a esse serviço.
- Os dados são salvos com Pickle. Não abra arquivos `.pkl` de origem desconhecida.
- As senhas de Wi-Fi que já vêm preenchidas são apenas de demonstração.

## Validação

Os dois testes do núcleo passaram em Linux. A interface também foi aberta em Linux, com os comandos por texto. O microfone e o Windows ainda não foram testados. Veja os [detalhes](VALIDACAO.md) e os [próximos passos](PENDENCIAS.md).

## Origem

O projeto nasceu como trabalho em grupo da disciplina de Programação Orientada a Objetos. O histórico e as contribuições de cada pessoa estão no [repositório original](https://github.com/itsmelfreitas/Smart-Home).
