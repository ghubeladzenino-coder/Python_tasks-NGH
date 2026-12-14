sec = int(input("შეიყვანეთ წამების რაოდენობა: "))

saatebi = sec // 3600
darchenili = sec % 3600
tsutebi = darchenili // 60
tsamebi = darchenili % 60

print(saatebi, "საათი,", tsutebi, "წუთი,", tsamebi, "წამი")