def romanToInt(s):
    num = int(s)
    answer = ''
    if num < 0:
        answer = 'cannot convert negative numbers'
        return answer
    elif num == 0:
        answer = '0'
        return answer
    while num != 0:
        if num // 1000 >= 1:
            answer += 'M'
            num -= 1000
        elif num % 1000 >= 900:
            answer += 'CM'
            num -= 900
        elif num // 500 >= 1:
            answer += 'D'
            num -= 500
        elif num % 500 >= 400:
            answer += 'CD'
            num -= 400
        elif num // 100 >= 1:
            answer += 'C'
            num -= 100
        elif num % 100 >= 90:
            answer += 'XC'
            num -= 90
        elif num // 50 >= 1:
            answer += 'L'
            num -= 50
        elif num % 50 >= 40:
            answer += 'XL'
            num -= 40
        elif num // 10 >= 1:
            answer += 'X'
            num -= 10
        elif num % 10 >= 9:
            answer += 'IX'
            num -= 9
        elif num // 5 >= 1:
            answer += 'V'
            num -= 5
        elif num % 5 >= 4:
            answer += 'IV'
            num -= 4
        elif num // 1 >= 1:
            answer += 'I'
            num -= 1
        else:
            answer += '0'
    return answer

# print(romanToInt(950))

def intToRomanian(s):
    num = int(s)
    if num < 0:
        return "cannot convert negative values"
    elif num == 0:
        return 0
    answer = ''
    romanian_map = {1000: 'M', 900: 'CM', 500: 'D', 400: 'CD', 100: 'C', 90: 'XC', 50: 'L', 40: 'XL', 10: 'X', 9: 'IX', 5: 'V', 4: 'IV', 1: 'I'}
    for number, value in romanian_map.items():
        while num >= number:
            answer += value
            num -= number
    return answer

print(intToRomanian(3749))

def RomanianToInt(s):
    num = s
    answer = int()
    romanian_map = {'M': 1000, 'CM': 900, 'D': 500, 'CD': 400, 'C': 100, 'XC': 90, 'L': 50, 'XL': 40, 'X': 10, 'IX': 9, 'V': 5, 'IV': 4, 'I': 1}
    for i in range(len(num)):
        if i == len(num) - 1:
            answer += romanian_map.get(num[i])
        elif romanian_map.get(num[i]) < romanian_map.get(num[i+1]):
            answer -= romanian_map.get(num[i])
        else:
            answer += romanian_map.get(num[i])
    return answer
            
print(romanToInt(950))