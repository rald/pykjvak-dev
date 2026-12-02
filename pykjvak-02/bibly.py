from info import Info
from lexer import Lexer
from parser import Parser


infos = []
fin = open("kjvak.inf","r")
for line in fin:
	parts=line.split('|')
	infos.append(Info(
		parts[0],
		[x.strip() for x in parts[1].split('/')],
		int(parts[2]),
		int(parts[3]),
		[int(x.strip()) for x in parts[4].split(',')]
	))



tokens = Lexer.lex("1 Jn 2:3-5")

for token in tokens:
	print(token)

parser = Parser(infos,tokens)
cites = parser.parse()

for cite in cites:
    print(cite)
