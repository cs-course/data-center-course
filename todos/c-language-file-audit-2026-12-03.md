# C 语言 file 章内容排查（对齐 struct/pointer 两章口径）

> 排查日期：2026-12-03（周四）
> 对象：`c-language-file.md`（1125 行，约 55 页）
> 背景：struct 章 12-02 全章排查发现 P12 字段错位、P40 位域错误断言等硬伤；本次按同一标准复查 file 章。
> 实测环境：`clang -std=c11`（x86_64 / MSVC 运行时）；测试文件在 `D:/tmp_cprobe/`，每项均有可复现输出。
> 11-24 已修 4 处（L111 全角等号、L407 全角逗号、L604 data_cal 原型、L643 name[20]）——本次不重复计入。

---

## 一、排查结论速览

| 级别 | 页/行 | 问题 | 实测证据 | 建议 |
|---|---|---|---|---|
| **严重** | L740 | `typedef unsigned int size_t;` 与 `<stdio.h>` 里的 `size_t` 重定义 | clang：`error: typedef redefinition with different types ('unsigned int' vs 'unsigned long long')`，**直接编译失败** | 删掉这行，改注「`size_t` 由标准库在 `<stddef.h>`/`<stdio.h>` 中定义」 |
| **严重** | L443 | 示例用 `gets(s)` | clang -std=c11：`error: call to undeclared function 'gets'`（C99 废弃、C11 移除，且天然缓冲区溢出） | 删 `gets` 对比行；L330「从 stdin 读数据的函数」清单同步删 `gets` |
| **严重** | L63 / L362 / L389 / L412（共 4 处） | `char ch` 接 `getchar()/fgetc()` 再比 `EOF` | 含 `0xFF` 字节的文件：`char ch` 版读 **0** 个字符（应为 3），`int ch` 版读 3 个。signed char 下 `0xFF`==`-1` 被误判文件尾 | 4 处 `char ch` → `int ch`；同一页 L489 的复制程序用的正是 `int ch`，可当正面样例 |
| **严重** | L584 / L546-553 | 分解程序 `while((fgets(...)!=NULL) && j++<len)` 吞行 | 25 行按 10 行切，实测得 `a=line01-10 / b=line12-21 / c=line23-25` —— **line11、line22 被静默丢弃**（应 10/10/5） | 改循环条件为 `while (j < len && fgets(a,80,fin) != NULL) { fputs(a,fout); j++; }`；伪代码页同步 |
| **严重** | L755-773 | 写示例「写法 1」「写法 2」在同一 `fp` 上**都执行**，数据写两遍 | 实测 a.dat 含 8 个 int；讲稿自己贴的 xxd 输出就是两组同样的 4 个 int——证明代码确实写重了，但正文当两种等价写法呈现 | 二选一：保留写法 1，把写法 2 注释掉并注明「任选其一，不要同时写」；xxd 输出同步改成 4 个 int |
| 中 | L793-799 | 文本 vs 二进制读：`fread` 后紧接 `fscanf`，注释写 `x=123` | 实测：同一 `fp` 上 `fread` 读走 `'1''2'` 后，`fscanf("%hd")` 得到 **3**，不是 123；配图 fig-08 画的是两次独立定位读取 | 两段之间加 `rewind(fp);` 或说明「两次独立实验」；注释与实测对齐 |
| 中 | L629 / L650 | `while (scanf(...) != EOF)` 判读文本数据 | 输入格式不匹配时 `scanf` 返回 0（非 EOF），循环恒真——实测 6 次仍不停（用 guard 才拦住）。二进制版 L953 用的是 `== 3`，全章口径不一致 | 改成 `while (scanf("%s%d%f", ...) == 3)` / `fscanf(...) == 3` |
| 中 | L347-351 | `freopen`「相当于 `fclose(fp); fp=fopen(...)`」 | 实测复用同一 `FILE*` 对象地址（`same_as_fp=1`），但语义上不重新分配——C 标准定义为关闭原流并重新关联，教学简化可接受，但「相当于」漏掉了「原指针仍有效」这一关键点 | 补一句「注意：`freopen` 复用同一个 FILE 对象，原指针依然有效；而 `fclose+fopen` 后旧指针失效」 |
| 中 | L1008 | 「文本文件**只能**顺序读写，因为其数据非定长，不能直接定位」 | 表述绝对化。文本文件也可用 `fseek` 定位（Linux 下等同二进制；Windows 下偏移量受文本转换限制，仍可 `fseek` 到 `ftell` 返回过的位置） | 改为「文本文件通常顺序读写；二进制文件因记录定长更适合随机读写」 |
| 轻 | L432 | `读取一个字符串(strlen(s) < n`>)` —— 多余 `>` | 排版笔误 | 改为 `strlen(s) < n` |
| 轻 | L946 / L965 | 形参名 `filenamme`（多一个 m），与声明 L930-931 的 `filename` 不一致 | C 允许形参与原型名不同，能编译，但属笔误 | 统一改回 `filename` |
| 轻 | L1004-1005 | `fscanf(fp,"%hd",&i); // x = 123`、`&c; // x = 'a'` —— 变量名 `i`/`c` 与注释里的 `x` 不符 | 片段里 `i`/`c` 也未声明 | 改注释为 `i = 123` / `c = 'a'`，或补 `short i; char c;` |
| 轻 | L340/341、L334 | 「将原本从键盘输入的数据**将**改为…」重复「将」；「**重定向**读取文件内容并显示」 | 文字笔误 | 顺手订正 |

---

## 二、严重问题详情

### 2.1 L740 `size_t` 重定义 —— 编译直接失败

```c
typedef unsigned int size_t;
size_t fread(void *ptr, size_t size, size_t n, FILE *stream);
```

讲稿想解释 `size_t` 是什么，但 `<stdio.h>`（MSVC 运行时经 `vcruntime.h`）已经把 `size_t` 定义为 `unsigned __int64`（x64）。学生把这段敲进 IDE：

```
error: typedef redefinition with different types ('unsigned int' vs 'unsigned long long')
```

这比 struct 章 P12 的 `08` 非法八进制更硬——`08` 是数据错，这个是**整页代码无法编译**。而且 struct 章 P54 已有同类表述问题（「`size_t` 在 `<stdio.h>` 中定义」不严谨），两章应一起统一口径：

> `size_t` 是标准库定义在 `<stddef.h>`（`<stdio.h>` 也会引入）的无符号整数类型，表示对象大小/元素个数，其具体宽度由实现决定（x64 通常是 8 字节）。

### 2.2 L443 `gets(s)` —— C11 已移除

```c
char s[10];
fgets(s, 10, stdin); // 换行符被读入
gets(s);             // 换行符不被读入
```

`gets` 因为无法指定缓冲区长度、天然溢出，C99 废弃、C11 从标准删除。clang -std=c11 实测 `error: call to undeclared function 'gets'`。即使某些编译器仍兼容，把 `gets` 和 `fgets` 并列当"等价对照"也在教一个危险习惯。L330「`getchar`、`gets`和`scanf`函数从`stdin`文件读数据」同样要删 `gets`。

若要保留"换行符是否被读入"的教学点，改用 `fgets` + 手动去尾：

```c
fgets(s, 10, stdin);         // 可能保留末尾 \n
s[strcspn(s, "\n")] = '\0';  // 去掉换行符
```

### 2.3 `char ch` + `EOF` —— 4 处系统性错误

出现在「键盘写入文件」L63、「freopen 重定向输出」L362、「读取显示」L389、「重定向读取」L412：

```c
char ch;
while ((ch = getchar()) != EOF)   /* 或 fgetc(fp) */
```

`getchar()/fgetc()` 返回 `int`（0~255 或 -1），赋给 `char` 后：

- signed char 平台：`0xFF` → `-1` → 与 `EOF` 相等，**遇到正常字节 0xFF 就提前结束**；
- unsigned char 平台：`EOF`(-1) → `255`，**永远不等于 EOF，死循环**。

实测构造含 `0xFF` 的文件：char 版读 0 字符，int 版读 3 字符。有意思的是同一章 L489 的复制程序用的是正确的 `int ch`——正好可以当正面案例，讲「为什么这里用 int 不用 char」。

### 2.4 L584 分解程序 `j++<len` —— 静默吞行

```c
while((fgets(a, 80, fin)!= NULL) && j++<len)
    fputs(a, fout);
```

`&&` 短路顺序：先读一行到 `a`，**再**判断 `j++<len`。当第 len+1 行读进来时，`fgets` 成功已覆盖 `a`，但 `j++<len` 为假退出——**这一行被读走却没写入任何文件**。下一个目标文件从更后面开始，每个文件都吞掉紧跟其后的第一行。

实测 25 行 / len=10 / 3 个目标文件：

```
a.txt: 10 行 line01…line10
b.txt: 10 行 line12…line21   ← line11 丢了
c.txt:  3 行 line23…line25   ← line22 丢了，且只剩 3 行
```

正确写法把计数判断放前面、读入后自增：

```c
while (j < len && fgets(a, 80, fin) != NULL) {
    fputs(a, fout);
    j++;
}
```

L546-553 的「分解流程」伪代码同样写「读 len 行或到文件尾」，没有体现这个坑，建议补一句「先判断行数再读，避免多读一行」。

### 2.5 L755-773 写示例两种写法叠加 —— 数据写两遍

```c
fwrite(x, sizeof(int), 4, fp);          /* 写法 1 */
for (int i = 0; i < 4; i++)             /* 写法 2 */
    fwrite(x + i, sizeof(int), 1, fp);
```

两段都在同一打开期内执行，等价于写 8 个 int。讲稿贴出的 xxd：

```
00000000: 0c00 0000 0800 0000 2200 0000 a501 0000
00000010: 0c00 0000 0800 0000 2200 0000 a501 0000   ← 同样 4 个 int 又写一遍
```

这恰好是实测结果。正文把它当"两种写法"讲，但学生照抄会得到重复数据。建议保留写法 1、把写法 2 改成注释形态（或反过来），并把 xxd 输出改成一行 4 个 int。

---

## 三、中等问题详情

- **L793-799**：`fread` 已读到 `'1''2'`（x=0x3231），下一次 `fscanf` 从 `'3'` 开始读，得到 3；配图 fig-08 画的是两次独立定位。修正：中间 `rewind(fp);`，或明确"两次独立实验"。
- **L629/L650**：`scanf` 返回**成功匹配的项数**，格式不匹配返回 0；只有真正读到 EOF 才返回 EOF。`!= EOF` 判循环会把 0 当成功，死循环。改成 `== 3` 与二进制版 L953 一致。
- **L347-351**：`freopen` 复用原 `FILE*` 对象（实测返回地址相同），"相当于 fclose+fopen"的说法漏掉"原指针仍有效"。教学简化可以，但要补关键差异。
- **L1008**：文本文件"只能顺序读写、不能直接定位"过于绝对，容易和后面 P1021 的 `fseek` 页打架。

---

## 四、与 struct 章的同类问题对照

| struct 章发现 | file 章对应 |
|---|---|
| P12 字段错位 / `08` 非法八进制（编译错） | L740 size_t 重定义、L443 gets（均为编译错） |
| P23「只能初始化第 1 个成员」C89 旧规 | L330 `gets` 列进标准读函数（C11 已移除） |
| P54 `size_t` 表述不严谨 | L740 同类，且更严重（真编译错） |
| P16 优先级措辞不准 | L1008「文本文件只能顺序读写」绝对化 |
| P64 代码片段无声明 | L1004-1005 `i`/`c` 未声明、注释变量名不符 |
| P24 小端前提未交代 | L796 `x=0x3231 低字节在前` 隐含小端（可参照 struct 章做法埋伏笔） |

---

## 五、执行记录（2026-12-03 晚，老大逐条裁定后）

老大批复：
- **2.1** 换说法加注释 → 实测注释救不了编译，已改为删除 typedef 行 + 文字说明（`size_t` 由 `<stddef.h>` 定义，x64 为 8 字节，不要自己 typedef）。
- **2.2** gets 确认删除；问 `puts` 是否有影响 → 无影响（输出函数，不写调用者缓冲区），保留 `puts`。L330 清单同步删 gets，L443 示例改为 `s[strcspn(s,"\n")]='\0';` 安全写法。
- **2.3** 问 0xFF 可否由 int 255 构造 → 可以（`fputc(255,fp)` / `fwrite` int 255）。老大已在 P19 加 POE 页；补 P20「揭晓」+ P21「实测」两页回收；L63 首次出现改 `int ch`。
- **2.4** 分解程序改为「现场翻车」POE：保留错误代码 + 翻车输出 + 预测 → P31 揭晓修复（10/10/5）。
- **2.5** 老大已用注释点明「8 个 int」，保留原样。

**实际改动**：
| 项 | 处置 |
|---|---|
| `typedef unsigned int size_t` | 删行，改文字说明 |
| `gets` | L330 清单删除；L443 示例改 `strcspn` 去换行；`puts` 保留 |
| `char ch` ×4 | L63/L397/L421 改 `int`；L361+L381 保留为翻车现场（POE） |
| char/EOF 揭晓 | 新增 P20「揭晓」+ P21「实测表」两页 |
| 分解程序 | 加 P29「现场翻车」+ P31「翻车修复」两页，实测 10/10/5 |
| `scanf/fscanf != EOF` | 两处改 `== 3` |
| `fread` 后 `fscanf` | 补 `rewind(fp)`，注释与实测一致 |
| 轻问题 | `strlen(s)<n>`、`filenamme`×4、`i/c` 注释与声明、"将…将改为" 全清 |

**验证**：
- `clang -std=c11 -Wno-deprecated-declarations` 实测修改后的关键片段：char=0/int=3、`fgets+strcspn` 去换行、`rewind` 后 fscanf=123、分解程序 10/10/5 且 line11/22 归位。
- `bin/marp c-language-file.md --no-stdin --images png` 导出 57 页，逐页截图确认 P19-P21、P29-P32 无裁切/无溢出；拆页前 P20 曾溢出，已拆成两页解决；P31 引用块引号错乱已改为普通段落。
- 整体重编译 `public/c-language-file.html`（57 页），残留检查：`typedef unsigned int size_t` / `gets(s)` / `filenamme` 均为 0；新增内容确认到位。
- **git 状态**：主仓与 public 均未提交，等老大手动 review 后提交。

---

## 六、实测记录

| 项 | 测试文件 | 结论 |
|---|---|---|
| char/EOF | `probe_eof.c` | char=0 字符 / int=3 字符 |
| size_t | `probe_size_t.c` | typedef redefinition，编译失败 |
| 写两遍 | `probe_write_twice.c` | a.dat 8 个 int |
| 分解吞行 | `probe_split.c` | 10/10/3，line11+line22 丢失 |
| scanf != EOF | `probe_scanf.c` | guard 拦住前循环 6 次不停 |
| gets | `probe_gets.c` | undeclared function，编译失败 |
| freopen | `probe_freopen.c` | 返回地址 == 原 fp |
| fread+fscanf | `probe_textbin.c` | 同一 fp 上 fscanf 得 3，非 123 |

> 全部测试均在 `D:/tmp_cprobe/`，可复现。
