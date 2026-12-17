"""Тикет 0: парсер лога осады.

Запуск: python3 siege.py siege_log.txt
"""
'''
# TODO: прочитать лог, посчитать урон, напечатать строки вида
# "Игрок <Имя> из гильдии <Тег> нанес <Урон> по воротам."

[EAGLE]Dark_Angel | 1540.5 | Active | 2
Базовый_урон * Множитель_состояния * (1 + 0.15 * Количество_баффов)
'''

import sys
import math


def main(path: str) -> None:
    file = open(path, 'r')
    for line in file:

        line = line.strip()
        if not line or line[0] != '[' or line.count('|') != 3: continue
        line = line.replace(',', '.')

        player_data, damage, weapon_state, buffs = [i.strip() for i in line.split('|')]

        guild = player_data[player_data.index('[')+1: player_data.index(']')]
        player = player_data[player_data.index(']')+1:]

        damage = damage.replace(' ', '')
        damage = float(damage)
        if not math.isfinite(damage): continue

        if weapon_state == 'Active' or 'active': state_factor = 1.5
        elif weapon_state == 'Broken' or 'BROKEN': state_factor = 0.5
        else: continue

        try: buffs = float(buffs) if buffs else 0
        except ValueError: buffs = 0

        total_dmg = damage * state_factor * (1 + 0.15*buffs)

        print(f'Игрок {player} из гильдии {guild} нанес {total_dmg:.2f} по воротам')

    file.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "siege_log.txt")
