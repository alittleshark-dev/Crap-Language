<!-- markdownlint-disable MD033 -->
<h1 align="center">Crap++</h1>

<p align="center">
  A programming language where syntax relies entirely on symbols for semantics.
</p>

> Crap++ 是一门以符号承载语义的编程语言。  
> 它抛弃了传统语言里那些冗杂的关键字，试图让符号本身直接成为语义。
>
> 它极简，但不温柔。  
> 比如 `::;` 就是一个死循环，你必须手动退出。  
> 所以把它放进普通项目里，基本等于灾难。
>
> 我不打算推广它。  
> 这只是我自己的成人礼。
>
> 如果你也好奇这种语法，欢迎加入面向屎山编程。

---

## 项目状态

> 赶工中....
>
> ~实则快烂尾了~

## 语法

| 语句 | 说明 | 示例 |
| :--- | :---: | :--- |
| `> <内容>;` | 输出语句 | `> "Hello World!";` |
| `[变量] < <提示>;` | 输入语句 | `< user_input;` |
| `<变量名> <值1> <值2>...;` | 列表 | `list 1 1;` |
| `<变量名>[<索引>]` | 列表访问 | `list[0];` |
| `<变量名>[<索引>] <值>` | 列表元素赋值 | `list[0] 1;` |
| `<变量名> <值>;` | 创建变量 | `a 24;` |
| `<条件> <真> : <假>;` | 条件判断 (If) | `a ?= 1 > "是"; : > "不是";;` |
| `:<语句>:;` | 死循环 | `a 0; :a+1; a<3? !: ;:;` |
| `!;` | 中断/跳出 (Break) | `!;` |
| `?=` | 等于 (Equal) | `x ?= 10 > "是的";: > "不是";;` |
| `?<` | 小于 | `x ?< 10 > "是的";: > "不是";;` |
| `?>` | 大于 | `x ?> 10 > "是的";: > "不是";;` |
| `()` | 括号/表达式分组 | `(1 + 2) * 3;` |
| `;` | 语句结束符 (End) | `> "End";` |
| `<函数名> [<参数1>, <参数2> ... <参数n>]: <函数体> !<返回值>;:` | 函数(Function) | `add a b : !a + b; :` |
| `<函数名> [<参数1>, <参数2> ... <参数n>];` | 函数调用(Function Call) | `> add 1 1;` |

## 进度

- [x] 词法分析器 (Lexer)
- [-] 语法分析器 (Parser)
- [ ] 代码生成器 (Code Generator)

## 怎么用?

```bash
git clone https://github.com/alittleshark-dev/Crap-Language.git
cd ./Crap-Language
python ./main.py [<Crap Source File>.crap]
```

---

Copyright (c) 2026 alittleshark-dev
