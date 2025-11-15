import time
import sys

class Tape:
    def __init__(self):
        self.onpos = 0
        self.uptape = [0] * 34 # uptape[0] is onpos 0, uptape[1] is onpos 1
        self.downtape = [0] * 33 # downtape[0] is onpos -1, downtape[1] is onpos -2

    def output(self):
        if self.onpos >= 0:
            return self.uptape[self.onpos]
        else:
            return self.downtape(-1 * self.onpos - 1)
        
    def increment(self):
        if self.onpos >= 0:
            self.uptape[self.onpos] += 1
        else:
            self.downtape(-1 * self.onpos - 1) += 1
    
    def decrement(self):
        if self.onpos >= 0:
            self.uptape[self.onpos] -= 1
        else:
            self.downtape(-1 * self.onpos - 1) -= 1
        
    def up(self):
        self.onpos += 1
        if self.onpos >= 35:
            self.uptape.append(0) # yeah im not bothered to check if its outside bounds rn

    def down(self):
        self.onpos -= 1
        if self.onpos <= -34:
            self.uptape.append(0) # yeah im not bothered to check if its outside bounds rn

    def debug_onpos(self):
        pass # print 2 lines up and down from onpos of tape

    def debug_origin(self):
        pass # print 2 lines up and down from origin of tape

def remove_non_commands(code):
        commands = list("123456789")
        return ''.join(c for c in code if c in commands)

def sixseven(code, input_tape, ascii=False):
    tape_left = Tape()
    tape_right = Tape()
    
    code = remove_non_commands(code)

    i = 0

    while i < len(code):
        char = code[i]
        i += 1

if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_tape = sys.argv[2] if (len(sys.argv) > 2 and sys.argv[2][0:2] != "--") else ""
        input_auto_zero = False if input_tape == "" else True

        with open(sys.argv[1], 'r') as file:
            sixseven(file.read(), input_tape=input_tape, input_auto_zero=input_auto_zero)
    else:
        print("Usage: python bf_intp.py [file] [args]") 