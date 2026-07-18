def respond(language):
    match language:
        case "Java":
            return "Hmm, coffee"
        case "Python":
            return "I'm not scared of snakes!"
        case "Rust":
            return "Don't drink too much water!"
        case "Go":
            return "Collect $200"
        case _:
            return "I'm sorry"


print(respond("Python"))
print(respond("Go"))
print(respond("Cobalt"))


def respond(language):
    match language:
        case "Java" | "JavaScript":
            return "Love these braces!"
        case "Python":
            return "I'm a lumberjack adn I don't need no braces"
        case _:
            return "I have no clue!"


print(respond("Python"))
print(respond("Go"))


symbols = {
    "F": "\u2192",
    "B": "\u2190",
    "L": "\u2191",
    "R": "\u2193",
    "pick": "\u2923",
    "drop": "\u2925"
}

print(symbols)


def op(command):
    match command:
        case "move F":
            return symbols["F"]
        case "move B":
            return symbols["B"]
        case "move L":
            return symbols["L"]
        case "move R":
            return symbols["R"]
        case "pick":
            return symbols["pick"]
        case "drop":
            return symbols["drop"]
        case _:
            raise ValueError(f'{command} does not compute!')

print([
    op("move F"),
    op("move F"),
    op("move L"),
    op("pick"),
    op("move R"),
    op("move L"),
    op("move F"),
    op("drop")
])


def op(command):
    match command:
        case ["move", ("F" | "B" | "L" | "R") as direction]:
            return symbols[direction]
        case "pick":
            return symbols["pick"]
        case "drop":
            return symbols["drop"]
        case _:
            raise ValueError(f'{command} does not compute!')


print(op(["move", "L"]))
# print(op(["move", "U"]))
print(op('pick'))
# print(op('fly'))


def op(command):
    match command:
        case ['move', *directions] if set(directions) < symbols.keys():
            return tuple(symbols[direction] for direction in directions)
        case 'pick':
            return symbols['pick']
        case 'drop':
            return symbols['drop']
        case _:
            raise ValueError(f'{command} does not compute!')


print([
    op(["move", "F", "F", "L"]),
    op('pick'),
    op(["move", "R", "L", "F"]),
    op('drop')
])
# print(op(["move", "up"]))

print("*" * 120)

l1 = ['a', 'b', 'c']
l2 = [10, 20, 30, 40]

print(list(zip(l1, l2)))

from itertools import zip_longest

print(list(zip_longest(l1, l2, fillvalue="???")))

l1 = (i ** 2 for i in range(4))
l2 = (i ** 3 for i in range(3))

print(list(zip(l1, l2)))

print(len(list(l1)) == len(list(l2)))
print(list(zip(l1, l2)))

l1 = (i ** 2 for i in range(4))
l2 = (i ** 3 for i in range(3))

result = zip(l1, l2, strict=True)
print(list(result))