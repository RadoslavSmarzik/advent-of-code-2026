file = open("input.txt", "r")
buttons = file.readline().split()

buttons.append('[do_not_push]')

def do_action(x, button):
    if '*' in button:
        return x * int(button[2:-1])
    elif '/' in button:
        return int(x / int(button[2:-1]))
    elif "->" in button:
        return int(str(x).replace(button[1 : button.index('-')], button[button.index('-') + 2 : -1]))
    elif "oct" in button:
        octal = oct(x)
        x = ""
        for c in octal:
            if c.isdigit():     
                x += c  
        return int(x)
    elif "bksp" in button:
        x = str(x)[:-1]
        if len(x) == 0:
            return 0
        else:
            return int(x)
    elif "do_not_push" in button:
        return x
    else:
        return int(str(x) + button[1:-1])

numbers = set()

for i in range(len(buttons)):
    for j in range(len(buttons)):
        for k in range(len(buttons)):
            number = 0
            number = do_action(number, buttons[i])
            number = do_action(number, buttons[j])
            number = do_action(number, buttons[k])
            numbers.add(number)

result = 0

for number in numbers:
    result += number

print(result)
