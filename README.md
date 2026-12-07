# SEL0337 — Projeto final, Parte 3
## Sistema embarcado de controle de acesso por RFID e sensor ultrassônico

**EESC-USP — São Carlos, dezembro de 2026**

**Integrantes e números USP:** preencher antes da entrega.

## 1. Problema e requisitos

O protótipo representa uma portaria automática: a Raspberry Pi 3 recebe o UID de uma tag RFID e mede a distância de um objeto. O LED pisca três vezes quando uma tag é lida e a distância está entre 2 e 10 cm, inclusive. O sistema registra novas tentativas em texto, evita repetições de uma mesma apresentação e bloqueia a sinalização quando não há eco válido ou a distância está fora do limite. O LED representa a liberação, sem uma fechadura física.

## 2. Arquitetura e justificativa

A Raspberry Pi 3, com Linux embarcado, realiza toda a aquisição, processamento, controle e registro. Não há ESP32. O RC522 usa SPI0/CE0 e o HC-SR04 usa GPIO para TRIG/ECHO. O LED é controlado por GPIO. A solução elimina a necessidade de comunicação entre duas plataformas e permite armazenar arquivos localmente.

```mermaid
flowchart LR
    A[RC522] -->|SPI| C[Raspberry Pi 3 / Linux]
    B[HC-SR04] -->|GPIO| C
    C --> D[LED]
    C --> E[acessos.txt]
```

## 3. Hardware e interfaces

Componentes: Raspberry Pi 3, RC522, tag RFID, HC-SR04, LED, resistores, protoboard e jumpers.

| Sinal | BCM | Pino físico |
|---|---:|---:|
| RC522 SDA/SS | 8 | 24 |
| RC522 SCK | 11 | 23 |
| RC522 MOSI | 10 | 19 |
| RC522 MISO | 9 | 21 |
| RC522 RST | 27 | 13 |
| RC522 VCC / GND | — | 1 / 6 |
| RC522 IRQ | — | Não conectado |
| HC-SR04 TRIG | 23 | 16 |
| HC-SR04 ECHO | 24 | 18 |
| HC-SR04 VCC / GND | — | 2 / 9 |
| LED ânodo / cátodo | 17 / — | 11 / 14 |

O RC522 recebe 3,3 V; o HC-SR04 recebe 5 V. O ECHO deve passar por divisor resistivo para proteger o GPIO (proposta: 1 kΩ em série e 1,8 kΩ ao GND). LED com resistor em série (proposta: 330 Ω); GND comum. A pinagem é derivada do código e da interface SPI0/CE0; os valores dos resistores e os jumpers não foram individualmente confirmados nas fotos. Ver [esquemático de referência](esquematico.svg).

## 4. Software e funcionamento

O arquivo `PratFinal.py` é uma cópia integral do código final fornecido pelo grupo. A biblioteca RPi.GPIO controla GPIO, enquanto pirc522 acessa o RFID. A inicialização consulta o registro 0x37, rejeitando 0x00 e 0xFF. A leitura reinicia o campo RF e aceita UIDs de 4 ou 7 bytes. A classe Antirrepeticao impede registros consecutivos do mesmo UID e rearma após três leituras sem tag ou uma apresentação de UID diferente.

A medição gera pulso TRIG nominal de 10 µs, mede o ECHO com relógio monotônico e aplica dois timeouts de 30 ms. A distância em cm é calculada por d = 34300 × Δt / (2 × 10⁹), com Δt em ns. Medidas fora de 2–400 cm são descartadas. A decisão de liberação requer uma tag e distância válida de 2–10 cm; a lista de autorização vazia permite qualquer UID compatível. O LED pisca três vezes (0,2 s ligado e 0,2 s desligado por ciclo). O encerramento libera GPIO e SPI.

O histórico `acessos.txt` é criado na pasta do programa, em UTF-8, com anexação de data, hora, TAG, distância e motivo. O resultado LIBERADO/NEGADO é exibido no terminal, não como campo separado no TXT. Não se utiliza Excel.

## 5. Execução

Na Raspberry Pi OS, habilitar SPI em `sudo raspi-config` (Interface Options > SPI) e reiniciar. Conferir `ls /dev/spidev*`. Usar ambiente Python com RPi.GPIO e pirc522 compatíveis com a versão empregada no laboratório. Se for necessário instalar em ambiente novo:

```bash
sudo apt install python3-venv python3-rpi.gpio python3-spidev
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install pi-rc522
python PratFinal.py
```

As versões das bibliotecas do laboratório não foram fornecidas; a compatibilidade da instalação precisa ser conferida. Aproximar um objeto entre 2 e 10 cm e apresentar a tag. Remover e reapresentar a tag para nova tentativa. Encerrar com Ctrl+C e consultar `cat acessos.txt`.

## 6. Resultados

| Entrada | Resposta prevista pelo código |
|---|---|
| Tag e distância entre 2 e 10 cm | Registra motivo de liberação e pisca LED |
| Tag e distância fora do limite | Registra motivo de negação; LED apagado |
| Tag e eco inválido | Registra motivo de negação; LED apagado |
| Sem tag ou UID repetido | Sem novo registro |

Dez verificações de software realizadas fora da Raspberry Pi passaram: sete casos de decisão, uma restrição de UID, uma sequência de antirrepetição e uma gravação de dois registros em arquivo temporário. Ver `testes_logica.txt`. O módulo RFID foi substituído por stub apenas durante importação; não houve teste de GPIO/SPI no ambiente externo.

As fotos fornecidas documentam a montagem física e estados aceso/apagado do LED externo. Não foram fornecidos o histórico real nem medições de distância ou tempo, portanto não são apresentados dados experimentais numéricos.

| Vista geral | LED apagado durante apresentação |
|---|---|
| <img src="fotos/1430721.jpg" width="260"> | <img src="fotos/1430771.jpg" width="260"> |
| LED aceso | Detalhe do LED aceso e tag |
| <img src="fotos/1430816.jpg" width="260"> | <img src="fotos/1430818.jpg" width="260"> |

Fonte: fotografias fornecidas pelo grupo.

## 7. Conclusão e limitações

A solução integra identificação RFID, proximidade, sinalização e armazenamento em Linux embarcado. A montagem demonstra a viabilidade em bancada. Para uso comercial, seriam necessários mecanismos robustos de autenticação, proteção elétrica, invólucro, armazenamento confiável, ensaios e um atuador físico. A Raspberry Pi é adequada ao desenvolvimento, mas o Linux de propósito geral e esperas bloqueantes não garantem tempo real estrito; uma placa dedicada pode reduzir custo, dimensões e consumo em produção. A identificação por UID isoladamente não é autenticação segura.

## Referências

- SEL0337. Roteiro do Projeto Final, Partes 1–3, pp. 8, 13–14.
- Código `PratFinal.txt` e fotografias fornecidas pelo grupo.
- [Relatório em PDF](Relatorio_Final_Portaria_SEL0337.pdf).
