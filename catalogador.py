from iqoptionapi.stable_api import IQ_Option
import time
from configobj import ConfigObj
import sys
from datetime import datetime
from tabulate import tabulate


def catag(API):

    ### CRIANDO ARQUIVO DE CONFIGURAÇÃO ####
    config = ConfigObj('config.txt')
    
    pares_abertos = []

    all_asset = API.get_all_open_time()

    # PROTEÇÃO: GARANTIR QUE get_all_open_time NÃO VOLTE NONE
    if all_asset is None:
        print("❌ Erro: API não respondeu os ativos.")
        return [], 2

    # COLETAR APENAS ATIVOS QUE REALMENTE EXISTEM E ESTÃO ABERTOS
    for par in all_asset.get('digital', {}):
        try:
            if all_asset['digital'][par]['open']:
                pares_abertos.append(par)
        except:
            pass

    for par in all_asset.get('turbo', {}):
        try:
            if all_asset['turbo'][par]['open']:
                if par not in pares_abertos:
                    pares_abertos.append(par)
        except:
            pass

    timeframe = 60
    qnt_velas  = 120

    global resultado
    resultado = []

    ###########################################
    #     FUNÇÃO SEGURA PARA PEGAR VELAS      #
    ###########################################

    def pegar_velas(par):
        try:
            velas = API.get_candles(par, timeframe, qnt_velas, time.time())

            # PROTEÇÃO: VERIFICAR SE A API RETORNOU ALGO
            if velas is None or len(velas) == 0:
                print(f"⚠ Velas vazias para {par}. Pulando...")
                return None

            return velas

        except Exception as e:
            print(f"❌ Erro ao obter velas de {par}: {e}")
            return None


    ###########################################
    #                MHI                      #
    ###########################################

    def mhi():
        global resultado

        for par in pares_abertos:

            velas = pegar_velas(par)
            if velas is None:
                continue

            doji = 0
            win = 0
            loss = 0
            gale1 = 0
            gale2 = 0

            for i in range(len(velas)):

                # PROTEÇÃO: NÃO ACESSAR i+1 e i+2 SE NÃO EXISTIREM
                if i+2 >= len(velas):
                    continue

                minutos = float(datetime.fromtimestamp(velas[i]['from']).strftime('%M')[1:])

                if minutos == 5 or minutos == 0:
                    try:
                        if i < 3:
                            continue

                        # Velas anteriores
                        vela1 = 'Verde' if velas[i-3]['open'] < velas[i-3]['close'] else 'Vermelha' if velas[i-3]['open'] > velas[i-3]['close'] else 'Doji'
                        vela2 = 'Verde' if velas[i-2]['open'] < velas[i-2]['close'] else 'Vermelha' if velas[i-2]['open'] > velas[i-2]['close'] else 'Doji'
                        vela3 = 'Verde' if velas[i-1]['open'] < velas[i-1]['close'] else 'Vermelha' if velas[i-1]['open'] > velas[i-1]['close'] else 'Doji'

                        # Entradas
                        entrada1 = 'Verde' if velas[i]['open'] < velas[i]['close'] else 'Vermelha' if velas[i]['open'] > velas[i]['close'] else 'Doji'
                        entrada2 = 'Verde' if velas[i+1]['open'] < velas[i+1]['close'] else 'Vermelha' if velas[i+1]['open'] > velas[i+1]['close'] else 'Doji'
                        entrada3 = 'Verde' if velas[i+2]['open'] < velas[i+2]['close'] else 'Vermelha' if velas[i+2]['open'] > velas[i+2]['close'] else 'Doji'

                        cores = [vela1, vela2, vela3]

                        if cores.count('Verde') > cores.count('Vermelha') and cores.count('Doji') == 0:
                            dir = 'Vermelha'
                        elif cores.count('Vermelha') > cores.count('Verde') and cores.count('Doji') == 0:
                            dir = 'Verde'
                        else:
                            doji += 1
                            continue

                        # Contagem de wins e gales
                        if entrada1 == dir:
                            win += 1
                        elif entrada2 == dir:
                            gale1 += 1
                        elif entrada3 == dir:
                            gale2 += 1
                        else:
                            loss += 1

                    except Exception as e:
                        print(f"Erro MHI em {par}: {e}")
                        continue

            total = win + gale1 + gale2 + loss
            if total == 0:
                continue

            resultado.append([
                'MHI', par,
                round(win/total*100, 2),
                round((win+gale1)/total*100, 2),
                round((win+gale1+gale2)/total*100, 2)
            ])


    ###########################################
    #           TORRES GÊMEAS                 #
    ###########################################

    def torres():
        global resultado

        for par in pares_abertos:

            velas = pegar_velas(par)
            if velas is None:
                continue

            doji = 0
            win = 0
            loss = 0
            gale1 = 0
            gale2 = 0

            for i in range(len(velas)):
                if i+2 >= len(velas):
                    continue

                minutos = float(datetime.fromtimestamp(velas[i]['from']).strftime('%M')[1:])

                if minutos == 4 or minutos == 9:
                    try:
                        if i < 4:
                            continue

                        vela1 = 'Verde' if velas[i-4]['open'] < velas[i-4]['close'] else 'Vermelha' if velas[i-4]['open'] > velas[i-4]['close'] else 'Doji'

                        entrada1 = 'Verde' if velas[i]['open'] < velas[i]['close'] else 'Vermelha' if velas[i]['open'] > velas[i]['close'] else 'Doji'
                        entrada2 = 'Verde' if velas[i+1]['open'] < velas[i+1]['close'] else 'Vermelha' if velas[i+1]['open'] > velas[i+1]['close'] else 'Doji'
                        entrada3 = 'Verde' if velas[i+2]['open'] < velas[i+2]['close'] else 'Vermelha' if velas[i+2]['open'] > velas[i+2]['close'] else 'Doji'

                        if vela1 == 'Doji':
                            doji += 1
                            continue

                        dir = 'Verde' if vela1 == 'Verde' else 'Vermelha'

                        if entrada1 == dir:
                            win += 1
                        elif entrada2 == dir:
                            gale1 += 1
                        elif entrada3 == dir:
                            gale2 += 1
                        else:
                            loss += 1

                    except Exception as e:
                        print(f"Erro TORRES em {par}: {e}")
                        continue

            total = win + gale1 + gale2 + loss
            if total == 0:
                continue

            resultado.append([
                'TORRES GÊMEAS', par,
                round(win/total*100, 2),
                round((win+gale1)/total*100, 2),
                round((win+gale1+gale2)/total*100, 2)
            ])


    ############################################
    # EXECUTAR CATALOGAÇÃO
    ############################################

    mhi()
    torres()

    # DEFINIR LINHA PELO MARTINGALE
    if config['MARTINGALE']['usar_martingale'] == 'S':
        nivel = int(config['MARTINGALE']['niveis_martingale'])
        linha = 2 if nivel == 0 else 3 if nivel == 1 else 4
    else:
        linha = 2

    lista_catalog = sorted(resultado, key=lambda x: x[linha], reverse=True)

    return lista_catalog, linha
