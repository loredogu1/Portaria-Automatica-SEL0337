# SEL0337 — Projetos em Sistemas Embarcados

## Projeto Final – Sistema de Controle de Acesso por RFID e Sensor Ultrassônico

**Escola de Engenharia de São Carlos — Universidade de São Paulo (EESC-USP)**  
**São Carlos — Dezembro de 2026**

**Alunos:**
- Guilherme Pereira Loredo — 11885190
- Pedro Calarge Jankauskis — 14602161

## 1. Introdução e objetivos

O projeto consiste no desenvolvimento de um protótipo de portaria automática utilizando uma Raspberry Pi 3, um leitor RFID RC522, um sensor ultrassônico HC-SR04 e um LED indicador. A proposta é combinar a identificação de uma tag RFID com a detecção de presença para simular a liberação de acesso a um ambiente.

O sistema realiza a leitura da tag e verifica se existe um objeto a uma distância entre 2 e 10 cm do sensor ultrassônico. Quando as duas condições são atendidas, o LED pisca três vezes, representando a autorização de entrada. As tentativas de acesso são registradas em um arquivo de texto para consulta posterior.

O objetivo é aplicar os conceitos de Linux embarcado, comunicação SPI, aquisição de dados de sensores, controle de GPIOs e armazenamento local de informações.

## 2. Requisitos e arquitetura do sistema

Os principais requisitos definidos para o protótipo foram:

- Identificar tags RFID compatíveis com o leitor RC522;
- Medir a distância de um objeto por meio do sensor HC-SR04;
- Sinalizar a liberação do acesso somente quando houver uma tag válida e a distância estiver entre 2 e 10 cm;
- Registrar as tentativas de acesso em um arquivo de texto;
- Evitar registros consecutivos de uma mesma apresentação da tag;
- Operar localmente, sem depender de conexão com a internet durante o funcionamento.

A Raspberry Pi 3 foi escolhida como plataforma de processamento por possuir suporte ao Linux embarcado, interfaces de comunicação e pinos GPIO, permitindo a integração direta com todos os componentes utilizados. Dessa forma, não foi necessário utilizar um microcontrolador adicional.

A Raspberry Pi é responsável pela leitura dos sensores, processamento das informações, tomada de decisão, acionamento do LED e armazenamento do histórico de acessos.

```mermaid
flowchart LR
    A[Leitor RFID RC522] -->|SPI| C[Raspberry Pi 3 / Linux]
    B[Sensor HC-SR04] <-->|GPIO: TRIG e ECHO| C
    C -->|GPIO| D[LED indicador]
    C --> E[Historico: acessos.txt]
```

## 3. Desenvolvimento do hardware

### 3.1. Componentes utilizados

| Componente | Função no sistema |
|---|---|
| Raspberry Pi 3 | Processamento, controle e armazenamento das informações |
| RFID RC522 | Leitura e identificação da tag RFID |
| Tag RFID | Identificação do usuário |
| HC-SR04 | Medição da distância e detecção de presença |
| LED | Sinalização visual da liberação de acesso |
| Resistores | Limitação de corrente e adequação dos níveis de tensão |
| Protoboard e jumpers | Montagem e interligação dos componentes |

### 3.2. Ligações elétricas

A numeração utilizada no programa segue o padrão BCM dos GPIOs da Raspberry Pi.

| Componente | Sinal | GPIO (BCM) | Pino físico |
|---|---|---:|---:|
| RC522 | SDA/SS (CE0) | 8 | 24 |
| RC522 | SCK | 11 | 23 |
| RC522 | MOSI | 10 | 19 |
| RC522 | MISO | 9 | 21 |
| RC522 | RST | 27 | 13 |
| RC522 | VCC (3,3 V) | — | 1 |
| RC522 | GND | — | 6 |
| RC522 | IRQ | — | Não conectado |
| HC-SR04 | TRIG | 23 | 16 |
| HC-SR04 | ECHO | 24 | 18 |
| HC-SR04 | VCC (5 V) | — | 2 |
| HC-SR04 | GND | — | 9 |
| LED | Ânodo (com resistor em série) | 17 | 11 |
| LED | Cátodo | — | 14 (GND) |

O leitor RC522 utiliza o barramento SPI0, com seleção CE0, para a troca de informações com a Raspberry Pi. O sensor HC-SR04 utiliza dois GPIOs digitais, responsáveis pelo envio do pulso de disparo (TRIG) e pela recepção do eco (ECHO). O LED é controlado por uma saída digital.

Como os GPIOs da Raspberry Pi operam em 3,3 V, o sinal ECHO do HC-SR04, alimentado em 5 V, necessita de um divisor de tensão. No esquemático de referência, são indicados resistores de 1 kΩ em série com ECHO e 1,8 kΩ entre a entrada GPIO e GND, além de um resistor de 330 Ω em série com o LED. Todos os componentes compartilham a mesma referência de terra.

O esquemático do sistema está disponível em [esquematico.svg](esquematico.svg).

![Esquemático elétrico do sistema](esquematico.svg)

## 4. Desenvolvimento do software

O programa foi desenvolvido em Python e está disponível no arquivo [PratFinal.py](PratFinal.py). Foram utilizadas as bibliotecas RPi.GPIO, para configuração e controle dos GPIOs, e pirc522, para comunicação com o leitor RFID.

### 4.1. Leitura RFID

Durante a inicialização, o programa verifica a comunicação com o RC522 por meio da leitura do registrador de versão. Em seguida, realiza a busca por tags e converte o identificador (UID) recebido em uma sequência hexadecimal.

Na configuração utilizada, a lista de tags autorizadas encontra-se vazia, permitindo a identificação de qualquer tag compatível. O programa também permite restringir os acessos a UIDs previamente cadastrados por meio da variável `TAGS_AUTORIZADAS`.

Para evitar registros repetidos enquanto uma tag permanece próxima ao leitor, foi implementado um mecanismo de antirrepetição. Uma nova apresentação da mesma tag é reconhecida após três leituras consecutivas sem tag. A apresentação de um UID diferente também é considerada uma nova tentativa.

### 4.2. Medição de distância

O HC-SR04 recebe um pulso de disparo com duração nominal de 10 µs. A Raspberry Pi mede o intervalo de tempo correspondente ao sinal ECHO, que representa o percurso de ida e volta da onda ultrassônica.

A distância é calculada pela expressão:

$$d = \frac{v_s \cdot \Delta t}{2}$$

em que:

- $d$ é a distância até o objeto;
- $v_s$ é a velocidade do som no ar, adotada como 343 m/s;
- $\Delta t$ é o tempo de propagação de ida e volta.

O programa utiliza limites de espera de 30 ms para evitar que a ausência de eco interrompa o funcionamento do sistema. Medições fora da faixa de 2 a 400 cm são consideradas inválidas. Para a liberação do acesso, a faixa utilizada é de 2 a 10 cm.

### 4.3. Lógica de controle

A liberação do acesso ocorre quando a tag é aceita e o sensor ultrassônico detecta um objeto dentro do intervalo estabelecido. Nessa situação, o LED pisca três vezes, com intervalos de 0,2 segundo entre os estados ligado e desligado.

Quando as condições não são atendidas, não há acionamento do LED. A sinalização representa a abertura de uma portaria, sem a necessidade de uma fechadura ou cancela física no protótipo.

```mermaid
flowchart TD
    A[Inicializar GPIO e RFID] --> B[Ler tag RFID]
    B --> C{Nova apresentacao?}
    C -->|Nao| B
    C -->|Sim| D[Medir distancia]
    D --> E{Tag aceita e distancia de 2 a 10 cm?}
    E -->|Sim| F[Registrar motivo da liberacao]
    F --> G[Piscar LED tres vezes]
    G --> B
    E -->|Nao| H[Registrar motivo da negacao]
    H --> B
```

### 4.4. Registro de acessos

O sistema cria automaticamente o arquivo `acessos.txt` na mesma pasta do programa. Para cada nova tentativa de acesso, são armazenadas as seguintes informações:

- Data e horário;
- UID da tag RFID;
- Distância medida;
- Motivo da liberação ou da negação do acesso.

O resultado da tentativa (LIBERADO ou NEGADO) também é apresentado no terminal. Os registros são acrescentados ao arquivo sem apagar o histórico anterior, permitindo sua consulta mesmo após o encerramento do programa.

## 5. Execução

Para a execução do sistema, utiliza-se uma Raspberry Pi 3 com Linux embarcado. A interface SPI deve estar habilitada para permitir a comunicação com o leitor RC522. No Raspberry Pi OS, essa configuração pode ser realizada por meio do comando `sudo raspi-config`, selecionando **Interface Options > SPI**.

O ambiente Python deve possuir as bibliotecas `RPi.GPIO`, `spidev` e `pirc522`. Com o ambiente configurado, basta acessar a pasta do projeto e executar:

```bash
python3 PratFinal.py
```

Após a inicialização, aproxima-se um objeto do sensor ultrassônico e apresenta-se a tag ao leitor RFID. Caso a distância esteja entre 2 e 10 cm e a tag seja aceita, o LED pisca três vezes.

Para realizar uma nova tentativa com a mesma tag, é necessário afastá-la do leitor e apresentá-la novamente.

O histórico de acessos pode ser consultado no terminal com o comando:

```bash
cat acessos.txt
```

Para encerrar a execução, utiliza-se `Ctrl+C`. O programa desliga o LED e libera os recursos de GPIO e SPI.

## 6. Resultados

O protótipo foi implementado em bancada, integrando a Raspberry Pi 3, o leitor RFID, o sensor ultrassônico e o LED indicador. A montagem permitiu demonstrar a aplicação dos conceitos de comunicação com periféricos e controle de saídas digitais em uma plataforma com Linux embarcado.

A lógica implementada estabelece as seguintes respostas para as condições de operação:

| Condição | Resposta do sistema |
|---|---|
| Tag aceita e distância entre 2 e 10 cm | LED pisca três vezes e registra o motivo da liberação |
| Tag aceita e distância fora do intervalo | LED permanece apagado e registra o motivo da negação |
| Tag detectada e medição inválida | LED permanece apagado e registra o motivo da negação |
| Tag não cadastrada, quando há restrição de UIDs | LED permanece apagado e registra o motivo da negação |
| Ausência de tag | Não ocorre acionamento nem novo registro |
| Mesma tag mantida sobre o leitor | Não gera novo registro consecutivo |

O registro em arquivo de texto complementa a sinalização visual do LED, permitindo manter um histórico local das tentativas de acesso sem a necessidade de um banco de dados.

### 6.1. Montagem experimental

As fotografias a seguir apresentam a montagem realizada pelo grupo e os estados de acionamento do LED durante a demonstração do protótipo.

| Vista geral da montagem | LED apagado durante a apresentação da tag |
|:---:|:---:|
| <img src="fotos/1430721.jpg" width="320" alt="Vista geral da montagem"> | <img src="fotos/1430771.jpg" width="320" alt="LED apagado"> |
| **LED aceso durante a demonstração** | **Detalhe do LED aceso e da tag RFID** |
| <img src="fotos/1430816.jpg" width="320" alt="LED aceso"> | <img src="fotos/1430818.jpg" width="320" alt="Detalhe da tag e LED aceso"> |

*Fonte: registros fotográficos do grupo.*

## 7. Discussão e limitações

A utilização da Raspberry Pi como única plataforma simplificou a arquitetura do sistema, pois eliminou a necessidade de comunicação entre um microcontrolador e um computador embarcado. Além disso, o sistema operacional Linux facilitou a execução do programa em Python e o armazenamento local das informações.

Apesar dessas vantagens, uma placa de desenvolvimento como a Raspberry Pi pode não ser a alternativa mais adequada para a produção em larga escala de uma portaria eletrônica. Uma placa dedicada poderia proporcionar menor custo, consumo de energia e dimensões físicas, dependendo dos requisitos da aplicação.

Outro aspecto é que o Linux de propósito geral não garante tempos de resposta determinísticos. A medição do eco e o acionamento do LED são suficientes para a demonstração proposta, mas aplicações com requisitos rigorosos de tempo real exigiriam uma estratégia de controle mais adequada.

Para uma aplicação comercial, também seria necessário implementar mecanismos de autenticação mais seguros, proteção elétrica, um sistema de acionamento da fechadura e armazenamento confiável dos registros. A identificação apenas pelo UID de uma tag não é suficiente para garantir a segurança de uma portaria real.

## 8. Conclusão

O desenvolvimento do protótipo possibilitou integrar a leitura RFID, a medição de distância por ultrassom, a sinalização visual e o armazenamento de informações em uma única plataforma com Linux embarcado.

A lógica de controle combina a identificação da tag com a detecção de presença, simulando o funcionamento de uma portaria automática. O histórico de acessos e o mecanismo de antirrepetição complementam a aplicação, permitindo o acompanhamento das tentativas de entrada.

O projeto permitiu aplicar, de forma prática, conceitos de sistemas embarcados estudados na disciplina, incluindo comunicação SPI, manipulação de GPIOs, aquisição de dados, integração entre hardware e software e gerenciamento de informações.

## Referências e arquivos do projeto

- SEL0337 — Projetos em Sistemas Embarcados. Roteiro do Projeto Final, Parte 3, pp. 8, 13 e 14.
- [Código-fonte Python](PratFinal.py)
- [Esquemático elétrico](esquematico.svg)
- [Relatório final em PDF](Relatorio_Final_Portaria_SEL0337.pdf)
