#!/usr/bin/env python3
"""Portaria RFID + HC-SR04 + LED, Raspberry Pi 3. Python 3."""
import argparse
import time
import pirc522
from datetime import datetime
from pathlib import Path

# Todos os números são GPIO BCM, não pinos físicos.
TRIG = 23
ECHO = 24
LED = 17
RST = 27
DIST_MIN = 2.0
DIST_MAX = 10.0
PISCADAS = 3
INTERVALO = 0.2
# Vazio: permite qualquer tag compatível. Para restringir, ex.: {'A3B2910F'}.
TAGS_AUTORIZADAS = set()
BASE = Path(__file__).resolve().parent
ARQUIVO = BASE / 'acessos.txt'


def decidir(uid, distancia, autorizadas=None):
    if autorizadas is None:
        autorizadas = TAGS_AUTORIZADAS
    if not uid:
        return None, 'Sem tag'
    if autorizadas and uid not in autorizadas:
        return 'NEGADO', 'Tag não cadastrada'
    if distancia is None:
        return 'NEGADO', 'Sensor sem resposta'
    if not DIST_MIN <= distancia <= DIST_MAX:
        return 'NEGADO', 'Distância fora do intervalo'
    return 'LIBERADO', 'Tag lida e presença detectada'

class Registro:
    
    def __init__(self, caminho):
        self.caminho = Path(caminho)
        self.caminho.parent.mkdir(parents=True,exist_ok=True)
        self.caminho.touch(exist_ok=True)
        
    def adicionar(self, uid, distancia, resultado, motivo):
        
        agora = datetime.now()
        
        if distancia is None:
            dist = "Sem Resposta"
        else:
            dist = f"{distancia:.2f}cm"
        with open(self.caminho, "a", encoding="utf-8") as arquivo:
            
            arquivo.write(
                f"Data: {agora:%d/%m/%Y}\n"
                f"Hora: {agora:%H:%M:%S}\n"
                f"TAG: {uid}\n"
                f"Distancia: {dist}\n"
                f"Motivo: {motivo}\n"
                
                "--------------------------\n"
                )
        print(f"{uid} |{dist} | {resultado}")
def medir_distancia(gpio):
    """Pulso de 10 us e dois timeouts para não travar se não houver eco."""
    gpio.output(TRIG, False)
    time.sleep(0.000002)
    # Um ECHO já alto indica medição inválida neste instante.
    if gpio.input(ECHO):
        return None
    gpio.output(TRIG, True)
    time.sleep(0.000010)
    gpio.output(TRIG, False)
    limite = time.monotonic_ns() + 30_000_000
    while not gpio.input(ECHO):
        if time.monotonic_ns() >= limite:
            return None
    inicio = time.monotonic_ns()
    limite = inicio + 30_000_000
    while gpio.input(ECHO):
        if time.monotonic_ns() >= limite:
            return None
    fim = time.monotonic_ns()
    distancia = (fim - inicio) * 34300 / 2e9
    return distancia if 2 <= distancia <= 400 else None


def ler_uid(leitor):
    # Reinicia o campo RF para reler uma tag mantida sobre a antena.
    leitor.set_antenna(False)
    time.sleep(0.015)
    leitor.set_antenna(True)
    time.sleep(0.010)
    uid = leitor.read_id()
    if uid is None or len(uid) not in (4, 7):
        return None
    return ''.join(f'{b:02X}' for b in uid)


def piscar(gpio):
    for _ in range(PISCADAS):
        gpio.output(LED, True)
        time.sleep(INTERVALO)
        gpio.output(LED, False)
        time.sleep(INTERVALO)


class Antirrepeticao:
    """Uma tentativa por apresentação; rearma após 3 leituras sem tag."""
    def __init__(self):
        self.ultimo = None
        self.ausencias = 0

    def nova(self, uid):
        if uid is None:
            self.ausencias += 1
            if self.ausencias >= 3:
                self.ultimo = None
            return False
        self.ausencias = 0
        if uid == self.ultimo:
            return False
        self.ultimo = uid
        return True


def executar(caminho):
    import logging
    import RPi.GPIO as GPIO
    from pirc522 import RFID
    # Evita mensagens de timeout normais quando não há cartão.
    logging.getLogger('pirc522.rfid').setLevel(logging.ERROR)
    leitor = None
    led_configurado = False
    GPIO.setmode(GPIO.BCM)
    try:
        GPIO.setup(TRIG, GPIO.OUT, initial=GPIO.LOW)
        GPIO.setup(ECHO, GPIO.IN)
        GPIO.setup(LED, GPIO.OUT, initial=GPIO.LOW)
        led_configurado = True
        leitor = RFID(bus=0, device=0, pin_rst=RST, pin_irq=None, pin_mode=GPIO.BCM)
        versao = leitor.dev_read(0x37)
        print(f'Versão RC522: 0x{versao:02X}', flush=True)
        if versao in (0x00, 0xFF):
            raise RuntimeError('RC522 sem comunicação. Verifique SPI, alimentação e fios.')
        registro = Registro(caminho)
        controle = Antirrepeticao()
        print('Portaria iniciada. Aproxime o objeto e apresente uma tag. Ctrl+C encerra.', flush=True)
        while True:
            uid = ler_uid(leitor)
            if controle.nova(uid):
                distancia = medir_distancia(GPIO)
                resultado, motivo = decidir(uid, distancia)
                registro.adicionar(uid, distancia, resultado, motivo)
                if resultado == 'LIBERADO':
                    piscar(GPIO)
            time.sleep(0.1)
    finally:
        if led_configurado:
            GPIO.output(LED, False)
        if leitor is not None:
            leitor.spi.close()
        GPIO.cleanup()


def simular(caminho):
    """Demonstração sem GPIO: nunca grava no arquivo de acessos reais."""
    registro = Registro(caminho)
    for uid, distancia in [('A3B2910F', 7.4), ('A3B2910F', 15.0), ('00112233', None), ('00112233', 10.0)]:
        resultado, motivo = decidir(uid, distancia)
        registro.adicionar(uid, distancia, resultado, motivo)
    print('SIMULAÇÃO: os eventos acima são fictícios.')


def main():
    
    try:
        executar(ARQUIVO)
        
    except KeyboardInterrupt:
        print('\nSistema encerrado.')
if __name__ == '__main__':
    main()
