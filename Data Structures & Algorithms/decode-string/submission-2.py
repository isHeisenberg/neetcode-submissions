'''
KEY TAKEWAYS:

- isdigit(): per vedere se un char è una cifra

- num = num * 10 + int(char) per calcolarmi un numero
  cumulativo mentre sto iterando cifra per cifra
'''

# CON UN SOLO STACK ETEROGENEO
# ci metto tutto dentro anche i risultati nel mezzo
# infatti intere stringhe lunghe le calcolo e le metto
# se non è ] metto sempre dentro lo stack
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr_num = 0
        curr_string = ""

        for ch in s:
            if ch.isdigit():
                curr_num = curr_num * 10 + int(ch)
            elif ch == '[':
                stack.append((curr_string, curr_num))
                curr_string = ""
                curr_num = 0
            elif ch == ']':
                prev_string, volte = stack.pop()
                curr_string = prev_string + curr_string * volte
            else:
                curr_string += ch

        return curr_string





