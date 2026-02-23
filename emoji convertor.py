#splits
# everywhere the is a single space changes it to a split
message = input(">")
words = message.split()
emojis = {
    ':)' : '😊',
    ':(' : '☹'
}
outcome = ''
for splits in words:
   outcome += emojis.get(splits, splits)+ " "

print(outcome)


