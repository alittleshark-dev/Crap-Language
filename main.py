#              -*- coding: utf-8 -*-

# ==================================================
#                File: ./main.py
#        Copyright © alittleshark-dev 2026
#               Licensed under the 
#                   MIT License
#             See for details /LICENSE
# ==================================================

import lexer
import parser

code = '''
'''

error_code = """
> 1 * 2 * 4*;
"""

debug_code = """
> "Hello World";
a 23;
12 ?> 10
> "是的";
:
> "不是";
;
"""

text_code = debug_code

print("Input: Code")
print(text_code)

lex = lexer.Lexer(text_code)
for token in lex.tokenizer():
    print(token)

line = 1
par = parser.Parser(lex.token_code)
par.parser()
for node in par.aststack:
    print(f"[ln {line}]: {node}")
    line += 1
