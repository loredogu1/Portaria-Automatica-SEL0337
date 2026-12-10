# Parte 1 – Caracterização de Sistemas Embarcados

**Disciplina:** SEL0337 – Projetos em Sistemas Embarcados

**Instituição:** Escola de Engenharia de São Carlos – Universidade de São Paulo (EESC-USP)

**Alunos:**
- Guilherme Pereira Loredo – 11885190
- Pedro Calarge Jankauskis – 14602161

## 1. Seleção do sistema embarcado

### Porteiro eletrônico Intelbras XPE 1013 Plus ID

<p align="center">
  <img src="https://backend.intelbras.com/sites/default/files/2019-08/XPE1013_Persp_Dir.png" width="300">
</p>

<p align="center">
  Figura 1 – Porteiro eletrônico XPE 1013 Plus ID. Fonte: Intelbras.
</p>

O produto selecionado para o estudo foi o porteiro eletrônico Intelbras XPE 1013 Plus ID, um sistema embarcado destinado à comunicação e ao controle de acesso em ambientes residenciais e comerciais.

O equipamento permite identificar usuários por meio de tags RFID ou senhas, realizando o acionamento de fechaduras eletrônicas conforme as permissões cadastradas.

A escolha desse produto está relacionada ao projeto prático desenvolvido pelo grupo na Parte 3, que consiste em um sistema de portaria automática utilizando Raspberry Pi, identificação RFID e detecção de proximidade.

### 1.1. Principais funcionalidades

- Identificação de usuários por RFID;
- Controle de acesso por senha;
- Acionamento de fechaduras eletrônicas;
- Comunicação com apartamentos e portarias;
- Cadastro e gerenciamento de credenciais;
- Sinalização visual e sonora;
- Monitoramento da abertura de portas;
- Comunicação com centrais de controle de acesso.

### 1.2. Aplicações típicas

O equipamento pode ser empregado em condomínios residenciais, empresas, escritórios, instituições de ensino e outros ambientes que necessitam de controle de entrada de pessoas.

O produto pertence ao segmento de segurança eletrônica, automação predial e controle de acesso.

## 2. Características técnicas do sistema embarcado

### 2.1. Unidade de processamento

O equipamento possui um módulo eletrônico dedicado ao processamento dos comandos, à identificação de credenciais, à comunicação com dispositivos externos e ao acionamento das saídas.

A unidade de processamento deve executar funções como:

- Leitura e interpretação das credenciais RFID;
- Processamento dos comandos do teclado;
- Verificação das permissões de acesso;
- Controle das saídas;
- Gerenciamento das interfaces de comunicação.

O fabricante não especifica publicamente o modelo do processador, sua arquitetura ou frequência de operação nos documentos consultados.

### 2.2. Memória

O produto possui capacidade para armazenar até 4.000 tags RFID e 4.000 senhas de usuários.

A manutenção dessas informações após o desligamento do equipamento indica a necessidade de armazenamento não volátil.

Entretanto, a documentação consultada não informa a capacidade física da memória RAM, Flash, ROM ou EEPROM, nem a tecnologia específica utilizada para armazenar as credenciais.

### 2.3. Sistema operacional

O funcionamento do equipamento é baseado em firmware dedicado, responsável pelo gerenciamento das funções de controle de acesso.

Não foi identificado na documentação se o equipamento utiliza um sistema operacional de tempo real (RTOS), um sistema operacional de propósito geral ou uma implementação bare metal.

### 2.4. Interfaces de comunicação com fio

| Interface | Aplicação |
|---|---|
| RS485 | Integração com sistemas de controle de acesso |
| Micro-USB | Atualização do firmware |
| Ramal telefônico | Comunicação com centrais de portaria e PABX |
| DTMF | Transmissão de comandos por tons |
| Contatos elétricos | Integração com sensores, botoeiras e fechaduras |

A utilização do RS485 possibilita a comunicação com equipamentos externos de controle de acesso.

Os barramentos internos, como SPI, I2C e UART, não são detalhados pelo fabricante.

### 2.5. Interfaces de comunicação sem fio

O equipamento utiliza a tecnologia RFID (Radio Frequency Identification), operando na frequência de 13,56 MHz.

A tecnologia possibilita a identificação de credenciais sem a necessidade de contato físico entre o usuário e o leitor.

O leitor gera um campo eletromagnético que permite alimentar uma tag passiva e realizar a troca de informações necessárias à sua identificação.

Não foram identificadas funcionalidades Wi-Fi, Bluetooth, Zigbee ou LoRa na documentação do produto.

### 2.6. Entradas e saídas

O sistema possui interfaces destinadas à leitura de comandos e ao acionamento de dispositivos externos.

| Elemento | Tipo | Função |
|---|---|---|
| Teclado | Entrada | Digitação de senhas e comandos |
| Leitor RFID | Entrada | Identificação de credenciais |
| Botoeiras | Entrada | Solicitação de abertura |
| Sensores de porta | Entrada | Monitoramento da abertura |
| LEDs | Saída | Indicação do estado do sistema |
| Alto-falante | Saída | Comunicação e sinalização sonora |
| Relé | Saída | Acionamento de dispositivos externos |
| Saída para fechadura | Saída | Liberação física do acesso |

A documentação não apresenta informações detalhadas sobre os GPIOs internos, conversores ADC/DAC ou canais PWM.

### 2.7. Sensores e atuadores

Os principais elementos de entrada e saída são:

**Sensores e dispositivos de entrada:**

- Leitor de identificação RFID;
- Microfone para comunicação por voz;
- Teclado numérico;
- Entradas para até dois sensores externos de abertura;
- Entradas para até duas botoeiras.

**Atuadores e dispositivos de saída:**

- LEDs indicadores;
- Alto-falante;
- Relé de acionamento;
- Fechaduras eletromecânicas externas.

O processamento das informações permite determinar se uma solicitação de acesso deve ser atendida e realizar a sinalização correspondente.

### 2.8. Fonte de energia e alimentação

O equipamento permite alimentação pela rede elétrica ou por uma fonte externa de 12 Vcc e 1 A.

A arquitetura deve realizar a adequação das tensões necessárias ao funcionamento dos circuitos internos.

O fabricante não informa o modelo dos reguladores de tensão, a arquitetura do gerenciamento de energia ou a existência de um circuito interno de alimentação de emergência.

### 2.9. Firmware e atualizações

O produto permite a atualização de firmware por meio da interface USB.

O firmware é responsável pelo funcionamento dos periféricos, gerenciamento das credenciais, comunicação e execução das regras de controle de acesso.

As atualizações possibilitam a correção de problemas e a implementação de melhorias sem a substituição completa do hardware.

Não foi identificado suporte a atualizações remotas OTA na documentação consultada.

### 2.10. Segurança e proteção

O sistema possui mecanismos de controle de acesso baseados em credenciais RFID e senhas.

O cadastro de usuários permite restringir a entrada de pessoas não autorizadas.

Entre os mecanismos de segurança disponíveis, destacam-se:

- Cadastro e exclusão de credenciais;
- Senha de configuração;
- Controle de abertura de fechaduras;
- Monitoramento de portas;
- Sinalização de tentativas de acesso negadas.

A documentação consultada não detalha os algoritmos criptográficos empregados internamente.

A utilização de RFID, por si só, não garante segurança contra clonagem de credenciais, sendo necessária a adoção de mecanismos adequados de autenticação.

### 2.11. Armazenamento externo

Não foi identificado suporte a cartões microSD, discos rígidos ou outros dispositivos de armazenamento externo.

O produto possui capacidade própria de armazenamento de credenciais, podendo também integrar sistemas externos de gerenciamento de acesso.

### 2.12. Interface com o usuário

A interação com o equipamento ocorre por meio de um teclado de 13 teclas, leitor RFID, indicadores luminosos, microfone e alto-falante.

A sinalização visual permite identificar o resultado de uma solicitação de acesso:

- LED verde: acesso liberado;
- LED vermelho: acesso negado ou erro.

A combinação dessas interfaces permite a utilização do equipamento sem a necessidade de um computador conectado diretamente ao terminal.

## 3. Arquitetura funcional do sistema

O diagrama a seguir representa conceitualmente a organização funcional do equipamento, sem reproduzir o esquemático eletrônico interno do fabricante.

```mermaid
flowchart TD
    A[Tag RFID] --> B[Leitor RFID]
    C[Teclado] --> D[Unidade de processamento]
    B --> D
    E[Sensores de porta] --> D
    F[Botoeiras] --> D
    G[Memoria de credenciais] <--> D
    H[Interface RS485] <--> D
    D --> I[LEDs indicadores]
    D --> J[Sinalizacao sonora]
    D --> K[Rele de acionamento]
    K --> L[Fechadura eletronica]
    M[Fonte de alimentacao] --> D
```

A unidade de processamento recebe as informações provenientes dos dispositivos de entrada, verifica as condições de acesso e determina o acionamento das saídas.

Essa arquitetura caracteriza um sistema embarcado por possuir uma aplicação específica, integração entre hardware e software e interação direta com dispositivos físicos.

## 4. Validação científica

### 4.1. Artigo 1 – Fundamentos da tecnologia RFID

**Título:** An Introduction to RFID Technology

**Autor:** Roy Want

**Base de pesquisa:** IEEE Xplore

**Termos de busca:** RFID technology AND identification

**Ano de publicação:** 2006

**Periódico:** IEEE Pervasive Computing

**DOI:** 10.1109/MPRV.2006.2

**Referência:**

R. Want, "An Introduction to RFID Technology," IEEE Pervasive Computing, vol. 5, no. 1, pp. 25–33, 2006. doi: 10.1109/MPRV.2006.2.

[Acessar artigo](https://doi.org/10.1109/MPRV.2006.2)

[Texto completo disponibilizado pelo autor](https://www.researchgate.net/publication/3437143_An_Introduction_to_RFID_Technology)

#### Resumo

O artigo apresenta os princípios de funcionamento da identificação por radiofrequência, abordando tags ativas e passivas, comunicação eletromagnética e aplicações da tecnologia. O autor discute as vantagens da identificação sem contato físico, além dos desafios associados ao custo, alcance de comunicação e privacidade. O estudo fornece fundamentos importantes para a compreensão de sistemas embarcados que utilizam RFID.

#### Análise crítica

**Qual é a questão de pesquisa principal abordada pelo artigo?**

O trabalho busca explicar os fundamentos da tecnologia RFID, suas possibilidades de aplicação e os desafios técnicos e econômicos relacionados à sua adoção.

**Qual é a importância do problema tratado para a área do conhecimento?**

A identificação automática sem contato permite desenvolver sistemas embarcados capazes de reconhecer objetos e usuários, reduzindo a necessidade de intervenção manual. Essa tecnologia é especialmente relevante para automação industrial, logística e controle de acesso.

**Os autores mencionam limitações do estudo ou da tecnologia?**

O artigo discute desafios relacionados aos custos dos dispositivos e à privacidade dos usuários. Por ter sido publicado em 2006, também possui a limitação temporal de não contemplar tecnologias de autenticação desenvolvidas posteriormente.

**Que pergunta ou crítica poderia ser feita ao autor?**

Quais mecanismos modernos de autenticação poderiam ser empregados para aumentar a segurança de sistemas RFID de baixo custo, mantendo a simplicidade de implementação em dispositivos embarcados?

**Relação com o projeto desenvolvido:**

O artigo fundamenta a utilização do leitor RFID RC522 empregado no protótipo, permitindo compreender a comunicação entre o leitor e as tags utilizadas para identificar os usuários.

### 4.2. Artigo 2 – Aplicação de RFID em sistemas de controle de acesso

**Título:** Standalone RFID Access Control System with Data-Integrity Verification Capabilities

**Autores:** Valentin Popa, Adrian I. Petrariu, Partemie M. Mutescu, Alexandru A. Maftei e Alexandru Lavric

**Base de pesquisa:** PubMed / Sensors

**Termos de busca:** RFID AND access control system

**Ano de publicação:** 2026

**Periódico:** Sensors

**DOI:** 10.3390/s26092892

**Referência:**

V. Popa, A. I. Petrariu, P. M. Mutescu, A. A. Maftei and A. Lavric, "Standalone RFID Access Control System with Data-Integrity Verification Capabilities," Sensors, vol. 26, no. 9, art. 2892, 2026. doi: 10.3390/s26092892.

[Acessar artigo completo](https://doi.org/10.3390/s26092892)

#### Resumo

O artigo apresenta um sistema descentralizado de controle de acesso utilizando RFID. As permissões são armazenadas nas credenciais e verificadas localmente, reduzindo a dependência de servidores centrais. A solução incorpora mecanismos de verificação da integridade dos dados e identificação de possíveis clonagens. O sistema foi implementado em um campus universitário e avaliado durante aproximadamente um ano.

#### Análise crítica

**Qual é a questão de pesquisa principal abordada pelo artigo?**

O trabalho investiga como desenvolver um sistema de controle de acesso RFID independente de uma infraestrutura centralizada, mantendo a confiabilidade e a integridade das credenciais.

**Qual é a importância do problema tratado para a área do conhecimento?**

A independência de servidores externos permite que sistemas embarcados continuem operando mesmo durante falhas de comunicação. Essa característica é importante para aplicações de segurança que necessitam de disponibilidade e confiabilidade.

**Os autores mencionam limitações do estudo ou da tecnologia?**

Os autores identificam oportunidades de melhoria relacionadas à revogação de cartões perdidos ou roubados, ao monitoramento remoto e à ampliação dos recursos de registro e auditoria.

**Que pergunta ou crítica poderia ser feita aos autores?**

Como o sistema se comportaria em uma instalação com um número significativamente maior de usuários e pontos de acesso, especialmente diante da necessidade de revogação imediata de credenciais?

**Relação com o projeto desenvolvido:**

O artigo apresenta uma aplicação semelhante ao protótipo desenvolvido pelo grupo, pois utiliza RFID para identificação e processamento local para decidir sobre a liberação de acesso. Também demonstra possibilidades de evolução relacionadas à segurança e ao gerenciamento das credenciais.

## 5. Comparação com o protótipo desenvolvido

| Característica | Produto comercial | Protótipo desenvolvido |
|---|---|---|
| Identificação RFID | 13,56 MHz | RC522 – 13,56 MHz |
| Processamento | Eletrônica dedicada | Raspberry Pi 3 |
| Detecção de presença | Não identificada | HC-SR04 |
| Sinalização visual | LEDs indicadores | LED |
| Acionamento físico | Fechadura eletrônica | Representado pelo LED |
| Credenciais | Cadastro de tags e senhas | Identificação por UID, com cadastro opcional |
| Armazenamento | Memória de credenciais | Histórico em arquivo TXT |
| Software | Firmware dedicado | Python e Linux embarcado |
| Aplicação | Controle de acesso comercial | Protótipo acadêmico |

O produto comercial apresenta uma arquitetura dedicada, voltada à segurança e à operação cotidiana.

Por outro lado, o protótipo desenvolvido pelo grupo utiliza uma plataforma de propósito geral, proporcionando maior flexibilidade para implementação, programação, experimentação e integração de sensores.

A Raspberry Pi possibilitou reunir a aquisição dos dados, o processamento, a sinalização visual e o armazenamento das tentativas de acesso em uma única plataforma.

A implementação acadêmica permite demonstrar os princípios fundamentais de funcionamento de uma portaria automatizada, embora não possua todos os mecanismos de segurança necessários a um produto comercial.

## 6. Conclusão

O estudo do porteiro eletrônico Intelbras XPE 1013 Plus ID permitiu identificar características fundamentais de sistemas embarcados aplicados ao controle de acesso, incluindo processamento dedicado, armazenamento de informações, comunicação, integração de sensores e acionamento de dispositivos externos.

A análise dos artigos científicos possibilitou compreender os fundamentos da tecnologia RFID, suas aplicações e os desafios relacionados à segurança e à confiabilidade.

A comparação com o protótipo desenvolvido na Parte 3 demonstra como tecnologias presentes em produtos comerciais podem ser exploradas em aplicações acadêmicas utilizando plataformas de desenvolvimento.

Assim, o trabalho relaciona os conceitos teóricos de sistemas embarcados com sua implementação prática.

## 7. Referências bibliográficas

[1] INTELBRAS. XPE 1013 Plus ID – Terminal dedicado porteiro eletrônico de 13 teclas. Página oficial do produto.

https://www.intelbras.com/pt-br/terminal-dedicado-porteiro-eletronico-de-13-teclas-xpe-1013-plus-id

[2] INTELBRAS. Manual do usuário – XPE 1001 Plus ID e XPE 1013 Plus ID.

https://backend.intelbras.com/sites/default/files/2026-09/Manual_XPE_1001_1013_Plus_ID_01-26_site_0.pdf

[3] INTELBRAS. Datasheet – XPE 1013 Plus ID.

https://backend.intelbras.com/sites/default/files/2024-01/DATASHEET%20%20XPE%201013%20PLUS%20ID%202.pdf

[4] WANT, R. An Introduction to RFID Technology. IEEE Pervasive Computing, v. 5, n. 1, p. 25–33, 2006.

https://doi.org/10.1109/MPRV.2006.2

[5] POPA, V.; PETRARIU, A. I.; MUTESCU, P. M.; MAFTEI, A. A.; LAVRIC, A. Standalone RFID Access Control System with Data-Integrity Verification Capabilities. Sensors, v. 26, n. 9, art. 2892, 2026.

https://doi.org/10.3390/s26092892

---

# Parte 3 – Implementação Prática do Sistema Embarcado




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
