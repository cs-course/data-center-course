---
marp: true
theme: gaia
title: 计算机系统结构
math: katex
paginate: true
---

# 第6章 外存系统

<!-- _class: lead -->

**施展**
武汉光电国家研究中心 & 计算机学院
华中科技大学

---

## 学习目标

- 掌握存储设备特性及其存储系统层次性结构
- 理解输入/输出过程及处理方式
- 掌握存储可靠性概念及提升方式
- 掌握磁盘阵列概念、分类和特点
- 掌握存储系统结构和处理过程


---

## 主要内容

- 6.1 外部存储系统
- 6.2 输入/输出系统
- 6.3 存储可靠性
- 6.4 磁盘阵列
- 6.5 存储系统结构


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.1 外部存储系统

- 内存容量有限、单位存储成本较高、掉电后数据会丢失
- 外部存储系统（外存系统，Storage System）持久化、低成本、可靠地保存大量数据
  - 外存介质、外存设备和外存系统
- 处理器不能直接访问外存，需要通过输入/输出（ Input/Output， I/O）机制
  - 由硬件和软件协作完成 I/O 过程和数据管理


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.1 外部存储系统 -6.1.1 存储层次

![w:400](images/ca-ch6/img-000-41a512244b8e.png)

- 完整的计算机存储系统包含内存和外存
- 从处理器角度从内至外可分为多个层次
  - 寄存器
  - Cache
  - 内存
  - 固态盘/磁盘/光盘
  - 磁带/光盘/网络存储
- 存储系统层次化的主要原因在于
  - 满足成本约束的情况，平衡存储容量和性能，使容量和成本接近最下层，而性能接近最上层
- 存储层次化的不利之处
  - 必须设计复杂的数据管理机制以保证数据正确地在不同层次间上下流动持久化、低成本、可靠保存大量数据


---

## 6.1.1 存储层次-数据总量和存储设备总量

- IDC 预测2020 年全球累计产生的数据总量已经达到 64.2 ZB，并且在2020 年至 2025 年间仍将以约 23%的年均复合增长率继续增长，2025年数据量达到175ZB
- 2018 年到 2025 年，所有存储设备的总出货量必须超过 22ZB，大约59%的存储容量来自磁盘，大约 26%的存储容量来自固态盘


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 6.1.1 存储层次-主存储设备特性

| 存储特性 | 磁盘 | 闪存固态盘 | 非易失性内存 |
|:---:|:---:|:---:|:---:|
| 容量（GB） | 103～104 | 102～103 | 101～102 |
| 物理寻址单元大小（Byte） | 512 | 103～104 | 8～64 |
| 企业级成本（元/GB） | 0.3 | 2 | 70 |
| IO带宽（IOPS） | 102 | 104～106 | 104～108 |
| 峰值带宽（MB/s） | 102 | 102～103 | 103～104 |
| 单读IO延迟（微秒） | 104 | 10～102 | 10-2～10-1 |
| 单写IO延迟（微秒） | 104 | 102～103 | 10-1～1 |
| 原地更新 | 是 | 否 | 可 |
| 存储单元更新次数 | ∞ | 102～106 | 106～108 |
| 接口类型 | SATA或SAS | SATA、PCIe或者NVMe | 内存总线 |
| 设备类型 | 块设备 | 块设备 | 内存设备 |
| 随机IO性能 | 低 | 高 | 高 |
| IO队列 | 单个队列 | 多核、多个队列 | CPU内存控制器 |
| IO调度器 | 块设备驱动 | 块设备驱动 | CPU内存控制器 |
| IO响应模式 | 异步/同步 | 异步/同步 | 异步/同步 |
| IO并行度 | 低 | 中、高 | 高 |
| 负载适应 | 连续大块IO读写 | 随机/连续读IO | 字节级离散型IO |
| 读写对称性 | 对称 | 写代价高 | 写代价高 |


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.1.2 主流存储介质 - 非易失性存储器

- 非易失性内存介质
  - 多种物理存储材料，包括相变存储器（Phase Change Memory，PCM），自旋转移扭矩随机存取存储器（Spin-Transfer Torque Random Access Memory，STT-RAM），阻变存储器（Resistive Random Access Memory，RRAM），Intel傲腾持久内存模块（Intel Optane DC Persistent Memory Module，PMM）

![w:362](images/ca-ch6/img-001-41b2b5d7c7aa.png)

  - PMM被插在内存总线上，连接到处理器的集成内存控制器（integrated memory controller，iMC）
  - 访问粒度为256字节（XPLine）
  - 多个PMM设备配置成交错模式（interleaving mode），来构成一个更大的存储体
  - 可以配置成内存模式（Memory mode）或应用直接访问模式（App Direct mode）


---

<style scoped>
  section { font-size: 14px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 66.5%; }
  .w2 { flex: 0 0 32.0%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 6.1.2 主流存储介质 - 固态硬盘-闪存介质

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>固态硬盘使用闪存（NAND Flash）介质来存储数据</li><li>闪存颗粒中的数据由保存在每个闪存单元中的电荷电压表示。不同类型的闪存单元可以存储不同数量比特，单层单元（Single-Layer Cell，SLC）、两层单元（Multi-Level Cell，MLC）、三层单元（Triple-Level Cell，TLC）和四层单元（Quad-Level Cell，QLC）分别存储1位、2位、3位和4位数据</li><li>闪存单元的浮栅门起到开关作用，闪存单元一次注入电子之后（写操作），在完全释放所存电子之前（擦除操作），不能再次注入，因此闪存固态盘不能原地更新；此外浮栅门开关次数有限，因此闪存单元会有擦写寿命（Program/Erase Cycle，P/E次数）。一般而言，层阶越高，闪存单元P/E次数越低。此外，由于闪存单元会漏电，通常使用保持时间（Retention time）描述数据有效保存时间。这也意味着固态盘长期不用也可能导致数据错误</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-002-f9755870fb9e.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch6/img-003-1d398377dbd8.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.1.2 主流存储介质 -固态硬盘结构

- 由于闪存颗粒的读写特性，闪存固态盘控制器具有复杂的系统结构，如图6.4所示。一个SSD内部通常包含多个闪存芯片（Chip），每个芯片又包含一个或多个逻辑单元（Die），每个逻辑单元进一步包含一个或多个闪存平面（Plane），闪存平面可以被并行地访问。一个闪存平面被划分为上千个闪存块（Block），一个块进一步被划分为几百个闪存页（Page），块是基本的擦除单位，而页是基本读写单位。闪存页在被写之前，必须先擦除其中的数据，而擦除操作一次必须擦除一整个闪存块。因此，在擦除之前，闪存块中有效的数据必须被迁移到其他块中的空闲页上，称之为垃圾回收（Gaggage Collection，GC）。在块被擦除完之后才能对该块中的页进行写操作。

- 固态盘内部还包含主机接口和固态硬盘控制器（含DRAM）。其中，主机接口负责与主机端进行通信；固态硬盘控制器主要包含一个闪存转换层（Flash Translation Layer，FTL），来隐藏NAND闪存的内部特性，为主机端提供统一的访问接口和逻辑块地址（Logical Block Address，LBA）。闪存转换层主要负责处理I/O请求，实现用户逻辑块地址到固态盘内部物理块地址的映射。此外，闪存转换层还负责执行磨损均衡和垃圾回收等功能

![w:400](images/ca-ch6/img-004-39407f576226.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 52.8%; }
  .w2 { flex: 0 0 21.5%; }
  .w3 { flex: 0 0 22.6%; }
  .w4 { flex: 0 0 100.0%; }
</style>

## 6.1.2 主流存储介质 -磁盘

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>机械硬盘主要由磁盘盘片、磁头、主轴与传动轴等组成</li><li>一块机械硬盘中一般会包含多个盘片，每个盘片包含两个面，每个盘面都有一个读/写磁头。每个盘面被划分成一个个磁道，每个磁道又进一步被划成相同数量的扇区</li><li>扇区是硬盘的最小物理读写单位，通常是512字节</li><li>一个磁盘包含一个或者多个共轴的圆形盘片，每个盘片包含大量同心磁道，每个磁片上的相同磁道构成了一个圆柱面。每个磁道上包含一组连续扇区</li><li>主轴马达保持盘片匀速转动，当要读写数据时，磁头会寻道移动到相应的磁道，然后等待相应扇区转到磁头位置时，磁头上读写装置开始工作。由于从图中可以看出，磁盘处理一个读写I/O时，其总延迟包括磁头寻道延迟、盘片旋转延迟和数据传输延迟</li><li>读写同一磁道上数据，就可避免额外的寻道时间</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-007-eb30aaeccaf1.png" alt="">
</div>
<div class="cell w3">
<img src="images/ca-ch6/img-006-88b092241814.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w4">
<img src="images/ca-ch6/img-005-aa6a03e5355f.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.1.2 主流存储介质 -磁盘-例题

- 例题 对于磁盘而言，读写一个 512 字节扇区的平均磁盘访问时间是多少？假设此时磁盘空闲，没有排队延迟；平均寻道时间是 5ms，顺序传输速度是 200MB/s，转速是 7200 转/分，控制器的开销是 0.1ms。
- 解答 平均磁盘访问时间 = 平均寻道时间 + 平均旋转延迟 + 传输时间 + 控制器开销=5+0.5/7200+0.5/200+0.1=5+4.2+0.0025+0.1=9.3（ ms）

![w:327](images/ca-ch6/img-008-6974625c4d10.png)


---

<style scoped>
  section { font-size: 14px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  img { max-height: 190px !important; }
  li { line-height: 1.1; margin: 0; }
  .cell li { line-height: 1.1; margin: 0; }
  .grid { gap: 6px; }
  .grow { gap: 9px; }
  .w1 { flex: 0 0 65.4%; }
  .w2 { flex: 0 0 33.1%; }
</style>

## 6.1.2 主流存储介质 -4 其他存储介质

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">U盘</p>
<p class="cap">磁带</p>
<p class="cap">光盘</p>
<img src="images/ca-ch6/img-009-e313b8d7df07.jpg" alt="">
<img src="images/ca-ch6/img-011-78fe051d0a29.jpg" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-010-7a3e9e7171af.jpg" alt="">
</div>
</div>
</div>


---

## 6.2输入/输出系统

- 处理器和外部设备交换数据，不能像存取内存一样，通过指令直接寻址访问，而是需要执行输入/输出（I/O）操作
- I/O过程需要硬件和软件的协同处理
- I/O硬件部分包括主机处理器、I/O设备、两者之间的物理通道(例如总线)和I/O控制硬件等
- I/O软件负责协调多个硬件部件完成I/O过程的程序，包括驱动程序等。


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.2.1 I/O硬件结构

- I/O 设备(I/O devices)通常分成两类：块设备(block devices)和字符设备(character devices)
  - 块设备存取数据的单位是固定大小、可寻址的块。存储设备基本都是块设备，例如磁盘、固态盘、蓝光光盘、USB盘等
  - 字符设备以字符为单位发送或接收一个字符流，不考虑寻址。常见字符设备有打印机、键盘和鼠标等设备
- 计算机系统中的I/O设备通过一级或者多级总线直接或者间接连接到CPU。通常，越靠近CPU的总线和设备速度越快
- 主机对所有设备进行统一编址，一般采用两种方式，第一种构建独立的设备地址空间（Port-Mapped I/O），把所有设备端口和内部寄存器统一编址；第二统一内存地址映射方式（Memory-Mapped I/O）
- 设备可以看成一个“I/O处理器”，接收并处理主机发出的I/O请求。I/O设备有自己内置控制器，通过I/O接口连接总线，具体执行设备和主机之间的数据交换


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 48.6%; }
  .w2 { flex: 0 0 49.8%; }
</style>

## 6.2.1 I/O硬件结构 –PCIe总线结构

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>PCIe是目前最为流行的高速总线，包含一个根组件（Root Complex）、多个终端点（End Point）和多个数据通道（lane），根组件包含多个根端口（root port），一对根端口和终端点组成一个点对点连接对</li><li style="margin-left:0.9em">PCI是并行总线，排线频率提升困难</li><li style="margin-left:0.9em">采用串行总线方式，也就是PCIe（PCIe Express）总线</li><li>PCIe使用交换组件（Switch）扩展连接更多终端点，还可以通过桥接芯片扩展连接到更多慢速总线。因此PCIe总线作为骨干可以通过树方式连接到大量外部设备，每个设备在总线地址空间（bus address）有唯一地址</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-012-d862900d948d.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.2.2 I/O控制过程

- 主机通过设备驱动程序(Device driver)具体执行I/O过程，例如给鼠标控制器发送指令，告诉下一步应该移动到哪里。驱动程序通过设置寄存器来和设备进行通讯，包括发送指令、读取设备状态和数据等。由于不同设备可能具有不同寄存器结构、通信协议、逻辑和时序，因此需要相匹配的设备驱动程序。主机和设备之间的I/O过程一般采用三种模式：
- 程序控制I/O
- 中断驱动（Interrupts）I/O
- 直接内存存取（Direct Memory Access，DMA）驱动I/O


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.2.3 I/O处理模式 - 概念及分类

- I/O处理是CPU和设备之间的交互处理过程，可以抽象为请求-服务模型或者客户端-服务器模型。主机发出I/O请求，设备进行服务响应
- 从请求程序来看，I/O请求可以分为同步I/O(Sync IO)和异步I/O模式(Async IO)
- 从服务程序来看，有阻塞IO(Blocking IO)和非阻塞两种方式IO(Non-blocking IO)
- 综合请求和服务程序，下面给出给出5种常用I/O处理模型：
  - 同步阻塞I/O模型
  - 异步阻塞I/O模型
  - 同步非阻塞I/O模型（同步轮询模型）
  - 非阻塞I/O复用模型
  - 非阻塞信号驱动I/O模型


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.2.3 I/O处理模式 -数据I/O优化处理

- 当两个设备之间有明显的速度差异，例如CPU和磁盘，通过会配置数据缓冲区（Buffer）。例如慢速设备把缓冲区写满后，会一次全部发送到快速设备；反之亦然。为了保证设备持续写入，可以使用双缓冲区，在每个缓冲区变满时交替使用
- 缓存（Cache）机制利用不同存储介质之间的性能差异和访问局域性，把数据副本保存在比通常存储数据的位置更快的访问位置
- 服务程序可以服务多个请求程序，因此可以使用请求队列维护待请求，在此基础之上，也可进一步执行队列调度优化整体性能


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.2.4 I/O性能

- 响应时间和吞吐量，同样适用于I/O，这两个指标往往具有一个平衡关系
- 吞吐率指标：I/O数（IOPS）和MByte/s

- 例题 假设 I/O 系统具有单个磁盘， 磁盘读写带宽为 200MB/s。 测试程序在一个 I/O 请求完成后立刻发送下一个请求，测试结果表明 1MB 大小的请求的响应时间是 5ms；而 0.1MB 大小的请求的响应时间为 2ms。这两种请求的实际磁盘吞吐率是多少？
- 解答 那么一秒钟内能够执行的 I/O 数量： IOPS1MB=200 个； IOPS0.1MB=500 个。
- 磁盘吞吐率 1MB =200×1MB/s=200MB/s
- 磁盘吞吐率 0.1MB =500×0.1MB/s=50MB/s
- 也就是在第一种情况下，磁盘带宽能够被 100%利用；而在第二种情况下，磁盘带宽利用率为25%。所以 IOPS 数值不能很好地反映实际的性能。

![w:322](images/ca-ch6/img-013-d0b6f335dc3b.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## F.3 排队理论 -F.3.1排队模型 -1 概念

- 构建数学模型来粗略计算请求-服务模型系统的响应时间和吞吐率，这种数学模型称之为排队论
- Little定律，建立平均任务数、新任务的平均到达率和执行任务的平均时间之间的关系
- 平均任务数=任务到达率×平均响应时间
- Little定律适用于任何处于平衡状态的系统，只要系统内部不会创建或者删除任务，并且有不受响应时间影响的稳定任务达到
- 假设系统处于平衡状态，因此请求输入速率必然等于请求输出速率

![w:560](images/ca-ch6/img-014-686349378f7d.png)

![w:391](images/ca-ch6/img-015-7ffe09a10026.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## F.3.1 排队模型

- ■服务时间Timesever——服务任务的平均时间；平均服务费率为1/服务时间，也用符号μ表示。
- ■排队时间Timequeue——队列中的平均排队时间。
- ■响应时间Timesystem——系统中的每个任务的平均响应时间，即排队时间和服务时间的总和。
- ■任务到达率Arrive rate——任务到达的平均数量/秒，也由符号λ表示。
- ■服务任务数量Lengthserver——正在服务中的平均任务数。
- ■队列长度Lengthqueue——队列的平均长度。
- ■系统中任务数Lengthsystem——系统中的平均任务数，它是队列长度和服务长度之和。
- Timequeue关注任务排队的时间，而Timesystem是从进入服务装置到完成的全部时间。因此是Timesystem=Timequeue+Timesever。使用Little定律得到服务中的平均任务数（Lengthserver）等于到达率×服务时间。服务器利用率是正在服务平均任务数除以服务率。对于单个服务器，服务速率为1/服务时间。因此，服务器利用率（每个服务器的平均数任务）
- 服务器利用率=Arrivalrate×Timeserver
- 服务利用率必须在0到1之间；否则服务装置将会过载，导致有任务不能被完成，这违反了系统处于平衡状态的假设。请注意，这个公式只是对Little定律的重述。利用率也称为服务强度，在许多场合中用符号ρ表示


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## F.3.2 请求服务分布模型

- 各种请求服务分布
  - 常数
  - 指数
  - 正态
  - 二项式

![w:506](images/ca-ch6/img-016-5fbf9bb14ec4.png)


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 51.3%; }
  .w2 { flex: 0 0 47.2%; }
</style>

## F.3.2 请求服务分布模型 -2 例子

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch6/img-017-69b14a96da97.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-018-386eed44933b.png" alt="">
<ul><li>在稳态情况下，Little定律能够很好地利用到黑盒服务器模型。</li></ul>
<p class="eq">Lengthqueue=到达率×Timequeue</p>
<ul><li>使用上述公式取代Timequeue。</li></ul>
<p class="eq">Lengthqueue=到达率×Timesever×服务器利用率/(1-服务器利用率)</p>
<p class="eq">由于到达率×Timesever=服务器利用率，我们进一步简化得到：</p>
<p class="eq">Lengthqueue=服务器利用率2/(1-服务器利用率)</p>
<ul><li>也就是排队情况和服务器利用率之间的关系。这符合直觉，任务越多，排队越长</li></ul>
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 14px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 39.6%; }
  .w2 { flex: 0 0 58.9%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## F.3.3 排队模型及其应用 -1 单队列模型

<div class="grid">
<div class="grow">
<div class="cell w1">
<p class="cap">■系统处于平衡状态。</p>
<ul><li>■两个连续请求到达之间的时间，称为到达间隔时间，是指数分布的，它表征了前面提到的到达率。</li><li>■请求源的数量不受限制。（这被称为无限队列；有限队列模型通常用于有限缓存场景，队列满时后续任务会被丢弃，这造成实际到达率随系统中等待任务数量而变化。）</li></ul>
<p class="cap">■服务器串行执行任务。</p>
<ul><li>■队列长度没有限制，遵循先进先出原则，所以必须完成所有排队的任务。</li></ul>
<p class="cap">■只有一台服务器。</p>
<ul><li>满足上述假设的队列模型称为M/M/1：第一个M是指请求到达间隔时间分布满足指数随机分布（C2=1）；第二个M指代服务时间分布也是指数分布（C2=1）；1代表只有一个服务器。M/M/1模型是一种简单且广泛使用的模型</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-019-160efc5492ec.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch6/img-020-97ed195411c9.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 46.5%; }
  .w2 { flex: 0 0 51.9%; }
</style>

## F.3.3 排队模型及其应用 -1 多队列模型

<div class="grid">
<div class="grow">
<div class="cell w1">
<img src="images/ca-ch6/img-021-2cf2b231a602.png" alt="">
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-022-709daabc3e83.png" alt="">
</div>
</div>
</div>


---

## 6.3 存储可靠性-概念

- 存储设备是数据持久化载体，其首要功能就是保证数据不丢失
- 对数据进行有效的保护已成为存储系统最为关键要求
- 当计算和传输设备产生错误时，可以通过重新计算或者重传保证数据可靠性，但前提是相应的数据应该保存完好
- 首先介绍可靠性相关概念，然后介绍存储系统可靠性的衡量指标和可靠性保障方法


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.3.1 可靠性概念及度量

- 计算机系统由多个软硬部件组成，设计合理方案减少系统故障和失效率
- 出错原因：错误（fault），差错（error），或者故障（failure）
  - 错误是在设计时模块所存在的潜在问题，它可能会产生一个或者多个差错
  - 差错是错误的表现形式、在服务时才会表现出来
  - 模块故障是由差错产生的，会导致模块不工作，故障是服务差错的实际表现
- 多种可靠性量化指标
  - 可靠度(Reliability)、可维护度(Maintainability)、可用度(Availability)和可执行度(Performability)，平均无故障时间（MTTF）、平均修复时间（MTTR）、平均故障间隔时间（MTBF）、平均数据丢失时间（MTTDL）等
- 可靠度：R(t) = P{x>t} 不可靠度为：F(t) = 1-R(t)
- 可用度

![w:560](images/ca-ch6/img-024-152d5d3ab6e4.png)

![w:400](images/ca-ch6/img-023-3b8aa16845c5.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.3.1 可靠性概念及度量 -MTTF、MTTR、MTBF

- 计算机系统由多个软硬部件组成，设计合理方案减少系统故障和失效率
- 系统可用性(Availability)定义为系统可以为用户所使用时间的百分比，即正常运行时间的百分比
- 提高MTTF有四种方法：
  - 避错( Fault Avoidance)
  - 容错(Fault Tolerance)
  - 除错(Error Removal
  - 差错预测(Error Forecasting)

![w:400](images/ca-ch6/img-025-06a2378092fd.png)

![w:394](images/ca-ch6/img-026-788763c15932.png)


---

<style scoped>
  section { font-size: 18px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.3.2 部件串并行系统的可靠性评估

![w:560](images/ca-ch6/img-027-ba261d639740.png)

- 串行和并行两种组织结构
- 系统包含N个组件，必须全部工作正常时，系统才正常；任一组件失效时，系统就失效，称为串联系统R=r1∩r2……∩rN
- 系统包含N个组件，只要其中一个工作正常，则系统就正常工作，只有全部组件都失效时，系统才失效F=f1∩f2……∩fN
- 串并行组合模式下的可靠性模型。假设系统中每个部件可靠性是相同的，n代表串行步骤的个数，m代表并行步骤的个数
- 串并联系统的可靠性，如果n个部件先构成的组件是串联结构，而m个组件进一步构成并联结构，则系统的整体可靠度。1-[1-Rin(t)]m
- 并串联系统的可靠性，如果m个部件先构成的组件是并联结构，而n个组件进一步构成串联结构，则系统的整体可靠度R(t) = [1-(1-Ri(t))m]n
- 计算机系统中器件越多可靠性降低：N器件的可靠性一般只有单个器件的 1/N


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 6.3.3 容错机制

- 容错机制成为存储系统提高系统可用性的主要方法
  - 副本技术
  - 纠删码技术
    - 分为系统码和非系统码
    - 任意r个数据分块丢失均能够通过存活的数据和校验分块解码出丢失数据，最大纠错上限为 ，其中为纠删码最小列距。符合条件 的纠删码称为最大距离可分（Maximum Distance Separable，MDS）码
    - 里德所罗门（Reed Solomon，RS）编码

![w:337](images/ca-ch6/img-028-931e33ed6849.png)

![w:397](images/ca-ch6/img-029-7fd6f727e436.png)


---

## 6.3.3 容错机制 – 例题

![w:642](images/ca-ch6/img-030-2817d4f5cdfd.png)


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – 概述

- 磁盘阵列（Redundant Array of Inexpensive /Independent Disks）：使用多个磁盘（包括驱动器）的组合来代替一个大容量的磁盘
  - 以条带为单位把数据均匀地分布到多个磁盘上，让多个磁盘并行工作
  - 当多个数据读/写请求并行处理，总的I/O性能提高了
    - 如果一个请求访问多个块，就可以由多个盘合作来并行处理
      - 提高了单个请求的数据传输率
    - 多个独立的请求可以由多个盘来并行地处理
      - 减少了I/O请求的排队等待时间


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.4 磁盘阵列 – 概述

- RAID逻辑上构成一个大盘

- 映射，也可称为虚拟化
- 实例：Linux DM:MD

- 块0

- 块1

- 块2

- 块3

- 块4

- 阵列控制核心

- 块5

- 块6

- 块7

- 块8

- 块0

- 块1

- 块2

- 块3

- 块9

- 块4

- 块5

- 块6

- 块7

- 块10

- 块8

- 块9

- 块10

- 块11

- 块11

- 块12

- 块13

- 块14

- 块15

- 逻辑盘

- 物理盘0

- 物理盘1

- 物理盘2

- 物理盘3


---

## 6.4 磁盘阵列 – 概述

- 条带中数据块是交叉存放的单位

  - 数据块大小是可以初始时配置，对性能有直接影响
  - 数据块小于磁盘和主机交换数据的单位就可能造成I/O放大
  - 数据块太大，磁盘间并行性就难以利用


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – 概述

- 冗余数据的计算方法以及存放方式

  - 如何计算冗余信息?
    - 大多都是采用奇偶校验码
    - 也有采用汉明码（Hamming code）或Reed-Solomon码
  - 如何把冗余信息分布到磁盘阵列中的各个盘?
    - 有两种方法：
      - 把冗余信息集中存放在少数的几个盘中
      - 把冗余信息均匀地存放到所有的盘中
      - （能避免出现热点问题）


---

<style scoped>
  section { font-size: 26px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – 概述

- RAID 级别（Level）

- RAID 0：数据分割，无容错能力
- RAID 1：镜像(双拷贝)
- RAID 2：海明码，不具有商业生命力
- RAID 3：并行，位交叉，单校验盘
- RAID 4：并行，块交叉，单校验盘
- RAID 5：独立，循环校验盘
- RAID 6：容双盘错，块交叉，近年被广泛重视
- RAID 10: RAID1 + RAID 0


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID0

- 1、RAID0

  - 非冗余磁盘阵列，无冗余信息
  - 把数据切分成条带，以条带为单位交叉地分布存放到多个磁盘中
  - 优点：
    - 空间利用率高；读写快；设计简单
  - 缺点：
    - 没有容错能力


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID0

- RAID 0 写

- 磁盘阵列控制器

- C

- D

- E

- F

- G

- H

- A

- B


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.4 磁盘阵列 – RAID0

- RAID 0 读

- 磁盘阵列控制器

- A

- A

- B

- B

- C

- C

- C

- D

- D

- D

- E

- E

- E

- F

- F

- F

- G

- G

- G

- H

- H

- H


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID0

- RAID 0 无法恢复

- 磁盘阵列控制器

- A

- B

- C

- C

- D

- D

- E

- E

- F

- F

- G

- G

- H

- H


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID1

- 2、RAID1

  - 镜像磁盘，对所有的磁盘数据提供一份冗余的备份
    - 每当把数据写入磁盘时，将该数据也写入其镜像盘。在系统中所有的数据都有两份

  - RAID1特点
    - 能实现快速的读取操作;对于写入操作，镜像的两个磁盘都要写入。但可并行进行，而且不需要计算校验信息，所以其速度比级别更高的RAID都快。
    - 可靠性很高，数据的恢复很简单。但实现成本最高


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID1

- RAID 1 写

- 磁盘阵列控制器

- A

- A

- B

- B

- C

- C

- D

- D


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID1

- RAID 1 读

- 磁盘阵列控制器

- A

- A

- A

- B

- B

- B

- C

- C

- C

- D

- D

- D


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID1

- RAID 1 恢复

- 磁盘阵列控制器

- A

- A

- B

- B

- C

- C

- D

- D


---

## 6.4 磁盘阵列 – RAID2

- 3、RAID 2

- 存储器式的磁盘阵列（按汉明纠错码的思路构建）
  - 含4个数据盘的RAID2


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID2

- 7/4 汉明纠错码

- h0 = b0   b1  b3
- h1 = b0  b2  b3
- h2 = b1  b2  b3
- H0(<1101>) = 0
- H1(<1101>) = 1
- H2(<1101>) = 0
- Hamming(<1101>) = <b3, b2, b1, h2, b0, h1, h0> = <1100110>
- 如果有1位反转了, 例如 <1110110>
- Hamming(<1111>) = <h2, h1, h0> = <111> 比较到 <010>, <101> 是错误的。 错误发生在bit 5。


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID3

- 4、RAID 3

  - 交叉奇偶校验磁盘阵列
    - 写数据时：为每行数据形成奇偶校验位并写入校验盘
    - 读出数据时：如果控制器发现某个磁盘出故障，就可以根据故障盘以外的所有其他盘中的正确信息恢复故障盘中的数据。（通过异或运算实现）
  - 细粒度的磁盘阵列，即采用的条带宽度较小。
    - （可以是1个字节或1位）
    - 多个磁盘的并行访问
    - 不能同时进行多个I/O请求的处理 。
  - 只需要一个校验盘，校验空间开销比较小。


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID3

- 位奇偶校验

  - 校验Parity ：计算位为1的个数,如果是偶数，则为0；否则为1
  - Parity(<b3, b2, b1, b0 >) = P0 = b0  b1  b2  b3
  - Parity(<b3, b2, b1, b0, p0>) = 0 所有位都是正确的
  - Parity(0110) = 0, Parity(01100) = 0
  - Parity(11100) = 1 => ERROR!
  - 奇偶校验能够检查到1位错误，但是不确定哪一位错误


---

## 6.4 磁盘阵列 – RAID4

- 5、RAID 4

  - 块交叉奇偶校验磁盘阵列
  - 采用比较大的条带，以块为单位进行交叉存放和计算奇偶校验。
    - 实现目标：能同时处理多个小规模访问请求


---

## 6.4 磁盘阵列 – RAID4

- RAID 4 读写特点

  - 读取操作
    - 每次只需访问数据所在的磁盘。
    - 仅在该磁盘出现故障时，才会去读校验盘，并进行数据的重建。
  - 写入操作
    - 写一块数据需要2次磁盘读和2次磁盘写操作。


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – RAID4

- RAID 4 写

- 磁盘阵列控制器

- A1

- A2

- A3

- AP


---

## 6.4 磁盘阵列 – RAID4

- RAID 4 写

| Block | Data |
|:---:|:---:|
| A1 | 11110000 |
| A2 | 11001100 |
| A3 | 10101010 |
| AP |  |


---

## 6.4 磁盘阵列 – RAID4

- RAID 4 写

| Block | Data |
|:---:|:---:|
| A1 | 11110000 |
| A2 | 11001100 |
| A3 | 10101010 |
| AP | 1 |


---

## 6.4 磁盘阵列 – RAID4

- RAID 4 写

| Block | Data |
|:---:|:---:|
| A1 | 11110000 |
| A2 | 11001100 |
| A3 | 10101010 |
| AP | 10010110 |


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 6.4 磁盘阵列 – RAID4

- RAID 4 写

- 磁盘阵列控制器

- B1

- B2

- B3

- BP

- A1

- A2

- A3

- AP

- C1

- C2

- C3

- CP

- D1

- D2

- D3

- DP


---

## 6.4 磁盘阵列 – RAID4

- RAID 4 更新过程

  - (1) 读数据A0旧值和校验码P旧值
- (2) 计算新校验码
      - P新值  = A0 旧值    P 旧值      A0’新值 (3) 写数据A0’新值 和校验码P新值


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.4 磁盘阵列 – RAID4

- RAID 4 更新过程

- 1001

- Write 0011 to disk 3

- 0000

- 磁盘阵列控制器

- 0011

- A1

- 1111

- A2

- 1100

- A3

- 1010

- AP

- 1001

- B1

- B2

- B3

- BP

- C1

- C2

- C3

- CP

- D1

- D2

- D3

- DP


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.4 磁盘阵列 – RAID4

- RAID 4恢复

- A1

- 1111

- B1

- C1

- D1

- 1100

- 1010

- 1001

- 磁盘阵列控制器

- A2

- A2

- A3

- A3

- AP

- AP

- B2

- B3

- BP

- C2

- C3

- CP

- D2

- D3

- DP


---

## 6.4 磁盘阵列 – RAID5

- 6、RAID 5

  - 块交叉分布奇偶校验磁盘阵列
  - 数据以块交叉的方式存于各盘，无专用冗余盘，奇偶校验信息均匀分布在所有磁盘上
  - 相对于RAID4，就是校验块分散在所有盘上


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 16px; }
  ul { margin: 0; }
  li { margin: 0.1em 0; line-height: 1.25; }
  table { font-size: 0.72em; margin: 0.2em auto; }
  th, td { padding: 1px 5px; }
  img { max-height: 270px; }
</style>

## 6.4 磁盘阵列 – RAID5

- RAID 5

- 磁盘阵列控制器

- AP

- A2

- A3

- A4

- B1

- BP

- B3

- B4

- C1

- C2

- CP

- C4

- D1

- D2

- D3

- DP


---

## 6.4磁盘阵列 – RAID6

- 7、RAID 6

  - P＋Q双校验磁盘阵列
  - 特点
    - 校验空间开销是RAID5的两倍
    - 容忍两个磁盘出错


---

## 6.4 磁盘阵列 – RAID10 & RAID01

- 8、RAID10与RAID01

  - RAID10又称为RAID1+0
    - 先进行镜像（RAID1），再进行条带存放（RAID0）


---

## 6.4 磁盘阵列 – RAID10 & RAID01

- RAID01又称为RAID0+1
    - 先进行条带存放（RAID0），再进行镜像（RAID1）


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.4 磁盘阵列 – 实现方式

- RAID的实现方式

- 实现盘阵列的方式主要有三种：
  - 软件方式：阵列管理软件由主机来实现（Linux MD）
    - 优点：成本低
    - 缺点：占用主机时间。
  - 阵列卡方式：把RAID管理软件固化在I/O控制卡上，从而可不占用主机时间，一般用于服务器和PC机
  - 专用磁盘阵列：一种基于通用接口总线的开放式平台，能够被多个服务器同时存取

![w:400](images/ca-ch6/img-031-39ed62455d10.png)


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.4 磁盘阵列 – 实现方式

- 大型企业级RAID

- EMC CLARiiON CX-4 Architecture

![w:484](images/ca-ch6/img-033-f17dd1c02da3.png)

![w:146](images/ca-ch6/img-032-1d4b2804d3a9.png)


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5 存储系统结构-6.5.1存储处理架构

- 存储系统不仅需要高性能I/O和可靠大容量存储，还需要提供数据存储组织管理的能力
- 应用程序可以通过标准接口方便存取海量数据
- 存储系统硬件包含三个部分，主机、总线和存储设备
  - 主机端存储功能进一步分为应用程序、文件系统、块存储模块、通用块设备驱动程序和I/O驱动模块
  - I/O驱动模块发送I/O请求通过总线达到设备端，设备控制器解析I/O请求，转换为对于物理存储介质进行读写操作
- 存储栈（Storage Stack）
  - 应用数据请求逐层下发送到设备，之后再逐层向上响应请求。每层都执行特定的处理
- 存储栈中每一层都会逻辑存取下一层中的“数据”
  - 这意味着，每一存储层需要给上层提供给存储视图（存储空间），类似于指令集体系结构中虚拟内存编址和存取
- 本地数据存储过程可以抽象为“在三级存储空间执行两次映射”
  - 第一级是文件命名空间到逻辑存储空间（数据块/页空间）的映射
  - 第二级是逻辑存储空间（卷/单元）到物理存储空间（存储设备/分区/单元）的映射
  - 第一级映射需要构建额外索引维护每个文件映射，索引自身也需存储。第二级映射通常采用地址算术映射方式


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 57.0%; }
  .w2 { flex: 0 0 41.5%; }
</style>

## 6.5.1 存储处理架构 - 存储栈

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li style="margin-left:0.9em">存储栈处理过程</li><li>文件系统为用户和应用程序提供文件目录树视图，内部把文件/目录读写请求转化为逻辑块层请求</li><li>而逻辑块层向上提供统一数据块地址空间，内部把逻辑块请求转换为设备块I/O请求</li><li>通用块层也提供I/O合并、写吸收等I/O优化调度，之后发送到相应的设备驱动层</li><li>设备驱动层执行设备相关的优化，例如针对磁盘， I/O调度方法对于I/O请求重排序，减少磁盘来回寻道</li><li>I/O设备驱动程序执行物理I/O，通过总线发送给设备端的控制器</li><li>而设备控制器具体负责对其内部存储介质的数据读写</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-034-569c328686e2.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 60.2%; }
  .w2 { flex: 0 0 38.3%; }
</style>

## 6.5.2 本地存储-数据处理流程

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>Linux本地存储系统结构，包括应用程序、操作系统和存储设备之间的数据处理流程</li><li>应用程序通过用户态标准I/O库，调用标准文件接口存取文件数据</li><li>文件系统把文件请求转化为相应数据块读写操作，通过缓存层、块存储层和驱动层，最终交给存储设备</li><li style="margin-left:0.9em">用户态标准I/O库会发起系统调用进入操作系统内核态，进而调用相应虚拟文件系统接口函数</li><li style="margin-left:0.9em">虚拟文件系统层提供通用文件存取接口，可以同时接受多个文件操作请求，进而调用具体文件系统实例的文件系统处理函数，虚拟文件系统层可以构建在多个文件系统实例之上</li><li style="margin-left:0.9em">文件系统把文件请求传化为相应数据块存取</li><li style="margin-left:0.9em">为了提高性能，操作系统提供页缓存机制加速数据块存取</li><li style="margin-left:0.9em">仅在数据块读缺失、或者脏块写入存储设备时，把相应块请求发送到通用块I/O层，这种内核处理模式保证文件系统实例是全局共享的，能够为多个应用程序提供并发文件操作服务</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-035-3a597244741b.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.2 本地存储- 设备驱动程序

- 现代操作系统为每个设备提供设备驱动程序，不同设备具有不同内部结构和操作时序
- 驱动程序定义一组编程接口
  - 完全隐藏设备的工作细节，内部把这些调用映射到物理设备的特有I/O操作上，包括对设备进行初始化、参数有效性检查、执行I/O过程、管理电源和日志等
  - 其他程序通过这组标准化调用实现高层设备存取，从而独立于特定设备的驱动程序。这也是计算机分层设计原则的应用
- 设备驱动程序会检查设备以确定请求是否能够被处理，如是则把相应的I/O指令发送给设备，在大多数情况下会等待直到设备完成该指令
  - 在阻塞模式下，驱动程序可以通过中断来解除阻塞状态
  - 在非阻塞模式下，驱动程序可以通过轮询检测完成信号，尽快响应请求完成
  - 设备驱动程序必须是可重入的，因为设备驱动程序会阻塞和唤醒然后再次阻塞。驱动程序不允许进行系统调用，但是它们通常需要与内核的其余模块进行交互
- 存储设备的I/O过程在主机和设备之间传输数据块，其I/O请求语义比较简单，通常包含读/写、设备ID、请求起始地址和请求数据块数量


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.2 本地存储-文件系统-1文件系统整体功能

- 文件系统和存储设备互为表里。存储设备是文件系统的底层物理“经济基础”，文件系统是存储设备的逻辑“上层建筑”
- 对应用程序而言，文件系统是最重要数据管理和存储系统
  - 对于文件和目录操作属于高层存取语义，方便应用程序的使用
  - 而数据块接口为低层简单块存取语义
- 文件系统为应用提供文件/目录数据抽象及相应处理接口，内部维护文件逻辑空间到物理存储空间之间的映射，并执行数据处理操作，屏蔽底层存储特性和I/O过程


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.2 本地存储-文件系统-2文件目录概念

- 存储系统中每个数据对象需要有唯一的名字（或者ID）
  - 应用程序才能通过名字编程访问数据对象，因此也可以认为逻辑存储空间就是存储对象的名字空间
- 文件是一个抽象的数据容器（数据对象），具有独立逻辑地址空间
  - 应用程序可以把数据序列化后保存到文件之中
  - 不同类型文件具有特定的内部数据组织格式（数据结构），例如标准视频和音频文件等
- 文件系统以文件和目录结构形式对外提供的统一命名空间，文件目录存储空间也称为命名空间，通常是树形结构的
  - 文件目录抽象容易被用户理解，容易扩展，方便寻址，有利于大量文件的组织和管理
- 文件命名空间一般会有根目录和路径
  - 绝对路径和相对路径


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.2 本地存储-文件系统-3文件目录结构和操作

- 文件存取操作，IEEE制定的POSIX（Portable Operating System Interface）是应用程序访问文件系统的API标准，定义了文件级存取接口及其操作语义

![w:614](images/ca-ch6/img-036-2e965f40cbf0.png)


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.2 本地存储-文件系统-4块存储空间

- 块存储空间：由一组固定大小单元线性编址构成，固定单元通常称为数据块Block（有时也称为页、段等），每个块具有唯一的地址编号Block-ID，存储空间大小就是数据块数量Block-Num和块大小Block-Size的乘积，存取块地址空间的数据比较简单，可以通过数据地址计算得到所属块地址和块内偏移
- 三个地方提供块存储空间：文件内部、逻辑卷、存储卷
- CPU访问的内存空间一般都是按照字节编址，其指令直接寻址范围显然受到CPU字长的限制
- CPU访问外储系统时，可以使用I/O请求中的间接寻址扩充可访问的外存储空间。数据块的逻辑地址称为LBA（Logical Block Address），而存储设备上的具体磁盘物理扇区或者固态盘的物理页数称之为物理块地址PBA（Physical Block Address）


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 46.8%; }
  .w2 { flex: 0 0 51.6%; }
  .w3 { flex: 0 0 100.0%; }
</style>

## 6.5.2 本地存储-文件系统-5文件/块地址映射

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>文件系统实现文件和文件目录结构到逻辑卷空间之间的映射</li><li style="margin-left:0.9em">核心是一组数据结构，称之为元数据</li></ul>
<p class="cap">文件系统的元数据</p>
<ul><li style="margin-left:0.9em">超级块、存储分配表、文件索引表、文件索引区和数据区等盘上数据结构（On-disk Data Structure）</li><li style="margin-left:0.9em">inode索引结构除记录文件的属性之外，inode中最重要的数据结构就是实现文件块-数据块索引结构，也就是文件内部逻辑块地址到逻辑卷块地址映射</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-037-a4e5e592e229.png" alt="">
</div>
</div>
<div class="grow">
<div class="cell w3">
<img src="images/ca-ch6/img-038-040253aec0ad.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 28px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.3 网络存储系统 -1本地和网络存储

- 本地存储结构称之为DAS结构（Direct-Attached Storage）
  - 在单机系统中，CPU通过外部（可能是多级）总线连接到物理存储设备，操作系统管理和组织存储设备中的数据，并且通过存储栈存取
  - 受限于总线电气特性和带宽，不能连接过多的存储设备
  - 四种基本网络存储结构
  - 存储区域网（SAN）
  - 附网存储（NAS）
  - iSCSI存储
  - 分布式文件系统


---

<style scoped>
  section { font-size: 30px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.3 网络存储系统 -2 附网存储（NAS）

- NAS 是通过网络向用户提供文件级服务的存储服务器，它将硬件和软件有机地集成在一起，为多个用户提供文件视图
  - ⑴ 异构平台下的文件共享：不同操作系统平台下的多个客户端可以很容易地共享NAS中的同一个文件⑵ 充分利用现有的局域网（LAN）结构
  - ⑶ 容易安装，使用和管理都很方便，实现即插即用
  - ⑷ 广泛的适用性：由于基于IP/Ethernet以及标准的NFS和CIFS，可以适应复杂的网络环境
  - ⑸ 较低的总拥有成本


---

<style scoped>
  section { font-size: 24px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.3 网络存储系统 -3 存储区域网（SAN）

- SAN是一种以网络为中心的存储结构。按照SNIA定义，SAN是一种利用专用网络（Fibre Channel）连接起来的可以在服务器和存储设备之间直接传送数据的存储网络系统。SAN可以理解对于本地总线扩展，变成交换结构。存储设备和SAN中的应用服务器之间采用的是block I/O的方式进行数据交换

- ⑴ 高性能、高速存取：目前Infiniband可提供100Gbps的带宽；⑵ 高可用性：具有更多的存储空间进行冗余；⑶ 集中存储和管理：通过整合各种不同的存储设备形成一个统一的存储池；⑷ 高可扩展性：服务器和存储设备相分离，两者的扩展可以独立进行；⑸支持更远的距离，另外通过光纤通道网卡、集线器、交换机等互联设备，用户可根据需要可以灵活地放置服务器和存储设备。在数据库等其它面向事务处理的应用场合，SAN的优势更加明显。SAN也有弱点：⑴ 设备的互操作性较差：依赖于专用网络协议。⑵ 多主机共享SAN需要额外协调软件


---

<style scoped>
  section { font-size: 20px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  .grid { display: flex; flex-direction: column; gap: 10px; }
  .grow { display: flex; gap: 14px; align-items: flex-start; }
  .cell { min-width: 0; }
  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }
  .cell li { line-height: 1.28; margin: 0.12em 0; }
  .cell table { font-size: 0.8em; margin: 6px 0; }
  .cell th, .cell td { padding: 2px 3px; }
  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;
                     overflow-wrap: anywhere; }
  .cell table.wide th, .cell table.wide td { padding: 0 1px; }
  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }
  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }
  .eq { font-family: "Cambria Math", "Times New Roman", serif;
         font-style: italic; margin: 6px 0; }
  .w1 { flex: 0 0 54.4%; }
  .w2 { flex: 0 0 44.0%; }
</style>

## 6.5.3 网络存储系统 -4 iSCSI存储

<div class="grid">
<div class="grow">
<div class="cell w1">
<ul><li>iSCSI在议TCP/IP封装SCSI存储协议，是一种IP的SAN</li><li>iSCSI采用Initiator/Target (启动设备/目标设备)的实现模式：Initiator发出iSCSI命令，而 Target接收到该命令后，负责解释和执行</li><li style="margin-left:0.9em">（1）当用户向一个iSCSItarget设备发出访问请求时，应用程序通过系统调用访问文件系统</li><li style="margin-left:0.9em">（2）文件系统首先解释这个I/O命令，分析I/O命令所在的设备和地址。然后它把这个请求发送给SCSI上层驱动程序</li><li style="margin-left:0.9em">（3）SCSI上层驱动程序把相应的I/O命令转化为SCSI命令，并发给iSCSIInitiator</li><li style="margin-left:0.9em">（4）iSCSIInitiator把SCSI命令封装打包，通过网络发送到iSCSITarget模块</li><li style="margin-left:0.9em">（5）当iSCSITarget模块收到iSCSI命令包后，它把iSCSI命令包中的SCSI命令发送到SCSI的底层驱动程序</li><li style="margin-left:0.9em">（6）由SCSI底层驱动程序完成I/O请求。把数据按原路返回给用户</li></ul>
</div>
<div class="cell w2">
<img src="images/ca-ch6/img-039-d4ce1e1cb406.png" alt="">
</div>
</div>
</div>


---

<style scoped>
  section { font-size: 16px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
  section { font-size: 14px; }
  h2 { font-size: 1.3em; }
  ul, p { margin: 0; }
  li { line-height: 1.1; margin: 0; }
  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }
  th, td { padding: 0 2px; word-break: break-all; }
  img { max-height: 120px !important; }
</style>

## 6.5.3 网络存储系统 -5 存储集群

![w:368](images/ca-ch6/img-040-67d66c733e62.png)

- 存储集群把多个存储节点、元数据服务器和客户服务器通过高速网络连接起来，通过元数据服务器对外提供统一命名空间。客户端从元数据服务器获取所请求文件的存储节点信息，然后直接存取相应的存储节点
- 这种三方合作I/O模式，使得存储集群具有良好的扩展性，能够扩展包含更多的存储节点和元数据服务器
- 存储集群通常使用分布式文件系统来统一管理所有存储节点（客户端、元数据服务器和存储节点）

- Lustre文件系统结构图

![w:360](images/ca-ch6/img-041-b06759ef0870.png)

- 阿里盘古存储系统框架图


---

<style scoped>
  section { font-size: 22px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 6.5.4 存储I/O路径分析

- 分析数据存取性能涉及到许多具体的细节，一个最为重要的方法就是分析数据的存取路径
- 存取路径包括物理过程和逻辑过程，前者是数据在硬件部件上实际数据传输的过程，而后者是软件对于数据的处理过程
- 存取路径是指请求和数据在存储系统中传递的通道
- 而存取路径就是从数据请求到物理存储设备之间的交互通道。之所以称之为交互通道，其原因在于它不是单向的，而是双向的，无论是读还是写过程都需要数据和命令的传输，这两个方面的过程往往占据双向过程中的某一边

![w:400](images/ca-ch6/img-042-65e0d0f9ab04.png)


---

<style scoped>
  section { font-size: 32px; padding: 40px 60px; }
  ul { margin: 0; }
  li { line-height: 1.35; margin: 0.2em 0; }
  table { font-size: 0.82em; margin: 0.35em auto; }
  th, td { padding: 2px 7px; }
  img { max-height: 280px !important; object-fit: contain; }
</style>

## 本章附录

- 附录 F 进一步介绍了外存系统相关的高级内容，并按照本章相关主题进行了分类
- 介绍了排队理论（附录 F.3）
- 附录 F 在 6.3 节基础之上讲解了可靠性概念及度量（附录 F.3.1）、容错机制（附录 F.3.2）
- 在 6.4节基础之上讲解了磁盘阵列实现（附录 F.4.1）；在 6.5 节基础之上讲解了文件系统（附录 F.5.1）和网络存储系统（附录 F.5.2）


---

## 本章小结

本章知识结构回顾：

- 6.1 外部存储系统
- 6.2 输入/输出系统
- 6.3 存储可靠性
- 6.4 磁盘阵列
- 6.5 存储系统结构


---

<!-- _class: lead -->

## 习题
