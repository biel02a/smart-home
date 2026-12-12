# Casa Inteligente

Simulador de automação residencial com gerenciamento de dispositivos e interface gráfica.

## Demonstração

![Demonstração do núcleo Python: cadastro, mudança de estado e reabertura.](docs/demo.gif)

O GIF mostra operações executadas no simulador com uma lâmpada fictícia, sem interface gráfica ou microfone.

## Tecnologias / conceitos

Python, CustomTkinter, SpeechRecognition, Pickle.

## Escopo registrado

- Cadastro e remoção de dispositivos.
- Simulação de lâmpadas, aparelhos de ar-condicionado e sensores.
- Controle de estados e persistência local.
- Interface com temas e comandos de voz.

## Estrutura

- `CasaInteligente.py`: classes, dispositivos e persistência.
- `main.py`: menu em terminal.
- `interface.py`: aplicação gráfica CustomTkinter.
- `tests/test_smoke.py`: testes básicos adicionados nesta preparação.

## Como executar

No Windows, usando PowerShell no diretório do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python interface.py
```

Para executar o menu sem interface gráfica:

```bash
python main.py
```

Para testes do núcleo:

```bash
python -m unittest discover -s tests -v
```

## Limitações

O Wi-Fi e os dispositivos são simulados, não há integração real comprovada com equipamentos ou Alexa. O reconhecimento de voz pode depender de microfone, serviço externo e internet. O áudio foi configurado para Windows; outros sistemas precisam de validação. A persistência usa Pickle: não abra arquivos `.pkl` de origem desconhecida. As senhas padrão são valores de demonstração, não credenciais de produção.

## Próximos passos

Capturas de tela e validação da interface e microfone no Windows.

## Validação

Dois testes do núcleo passaram em Linux: persistência/remoção e rejeição de ID inválido. Interface e voz no Windows não foram testadas nesta revisão.

