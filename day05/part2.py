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


all_numbers = set()

current_numbers = set([0])

i = 0

while True:
    all_numbers.update(current_numbers)
    new_current_numbers = set()
    for number in current_numbers:
        for button in buttons:
            new_number = do_action(number, button)
            if len(str(new_number)) > 4:
                new_number = number
            if not new_number in all_numbers:
                new_current_numbers.add(new_number)
    if len(new_current_numbers) == 0:
        break
    current_numbers = new_current_numbers

result = 0

for number in all_numbers:
    result += number

print(result)