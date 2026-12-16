<!-- markdownlint-disable MD033 -->
<h1 align="center">Crap++</h1>

<p align="center">
  A programming language where syntax relies entirely on symbols for semantics.
</p>

# Crap++ 是一门以符号承载语义的编程语言

> 即用符号表达语义
>
> 抛弃了传统语言里那些冗杂的关键字，试图让符号本身直接成为语义

它极简，但不并不好用

> 比如 `::;` 就是一个死循环，你必须手动退出

所以把它放进普通项目里，等同于灾难

因此我不打算推广它

> 这只是独属于我自己的成人礼罢了
>
> 如果你也好奇这种语法，那么欢迎加入面向屎山编程

# 项目状态

> 赶工中....
>
> ~实则快烂尾了~

# 架构

Crap++ 采用自研 IR 与 AOT 编译的设计。

源码 → 词法分析(lexer.py) → 语法分析(parser.py/AST语法树 ast_nodes.py) → AST → 语义分析 -> IR → AOT编译器 -> 目标代码

# 语法

| 语句 | 说明 | 示例 |
| :--- | :---: | :--- |
| `> <内容>;` | 输出语句 | `> "Hello World!";` |
| `[变量] < <输出提示>;` | 输入语句 | `input < "请输入";` |
| `<变量名> <值1> <值2>...;` | 列表 | `list 1 1;` |
| `<变量名>[<索引>]` | 列表访问 | `list[0];` |
| `<变量名>[<索引>] <值>` | 列表元素赋值 | `list[0] 1;` |
| `<变量名> <值>;` | 创建变量 | `a 24;` |
| `<条件> <真> : <假>;` | 条件判断 (If) | `a ?= 1 > "是"; : > "不是";;` |
| `:<语句>:;` | 死循环 | `a 0; :a+1; a<3? !: ;:;` |
| `!;` | 中断/跳出 (Break) | `!;` |
| `! <[变量名] [表达式] [数字]>;` | !作为返回值时 | `! a + b;` |
| `?=` | 等于 (Equal) | `x ?= 10 > "是的";: > "不是";;` |
| `?<` | 小于 | `x ?< 10 > "是的";: > "不是";;` |
| `?>` | 大于 | `x ?> 10 > "是的";: > "不是";;` |
| `<函数名> [<参数1>, <参数2> ... <参数n>]: <函数体> !<返回值>;:` | 函数(Function) | `add a b : !a + b; :` |
| `<函数名> [<参数1>, <参数2> ... <参数n>];` | 函数调用(Function Call) | `> add 1 1;` |

# 进度和计划

- [x] 词法分析器 (Lexer)
- [ ] 语法分析器 (Parser)
- [ ] 语义分析器 (Semantic Analyzer)
- [ ] IR 生成器 (IR Generator)
- [ ] AOT 代码生成器 (Code Generator)
- [ ] 第一个版本发布

# 怎么用?

因为还处在开发阶段暂不发布版本

```bash
git clone https://github.com/alittleshark-dev/Crap-Language.git
cd ./Crap-Language
python ./main.py
```

---

Copyright (c) 2026 alittleshark-dev
