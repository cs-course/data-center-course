#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
convert_pptx_to_marp.py — 将《计算机系统结构》PPTX 批量转换为 MARP 幻灯片。

用法:
    python convert_pptx_to_marp.py            # 转换全部章节
    python convert_pptx_to_marp.py ch2        # 只转换某一章（匹配 CHAPTERS 的 key）

产出:
    - 工作区根目录 ca-*.md（MARP 源文件，gaia 主题）
    - images/ca-chN/ 下的去重图片

版面还原与样式约定:
    原 PPT 为 16:9（13.33x7.5 in，正好对应 MARP 1280x720），大量页面是
    「左文右图 / 多图并排 / 图表并排 / 图+图注」的二维分栏。线性 markdown
    会把它们压成一列、破坏图文对应。因此:
      * 清晰分栏页 -> 该页内嵌 HTML 网格（flex 行/列，按原稿坐标推导宽度比例）
      * 单列页 / 图上散落标注的碎页 -> 保持 MARP 原生 markdown 语法
    **开篇绝不写全局 <style>**，以免改写 gaia 主题的整体风格（原生 35px /
    padding 70px）。仅当某页「分栏」或「原生字号下内容拥挤」时，才在该页
    注入 <style scoped>；scoped 只作用于当前页，其余页保持纯 markdown。
    MARP CLI 默认透传 raw HTML；注意 HTML 块内不解析 markdown 与 KaTeX，
    故网格页内容一律用纯 HTML 标签书写，公式用 <sup>/<sub> + 数学字体。
"""

import copy
import hashlib
import html as html_mod
import math
import os
import re
import sys
from io import BytesIO

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

try:
    from PIL import Image as PILImage
except ImportError:
    PILImage = None

PPT_DIR = r"d:\documents\portforlio\Course\computer-architecture\book\PPT"
IMG_ROOT = "images"

# (key, pptx 文件名, 输出 md, 图片子目录)
CHAPTERS = [
    ("ch1",  "ch1-计算机系统结构概述.pptx", "ca-overview.md",        "ca-ch1"),
    ("ch2",  "Ch2-指令系统.pptx",           "ca-isa.md",             "ca-ch2"),
    ("ch3",  "Ch3-流水线处理器.pptx",       "ca-pipeline.md",        "ca-ch3"),
    ("ch4",  "Ch4-指令级并行处理.pptx",     "ca-ilp.md",             "ca-ch4"),
    ("ch5",  "Ch5-内存系统.pptx",           "ca-memory.md",          "ca-ch5"),
    ("ch6",  "Ch6-外存系统.pptx",           "ca-storage.md",         "ca-ch6"),
    ("ch7",  "Ch7-数据级并行.pptx",         "ca-dlp.md",             "ca-ch7"),
    ("ch8",  "Ch8-多处理器.pptx",           "ca-multiprocessor.md",  "ca-ch8"),
    ("ch9",  "Ch9-计算机集群和数据中心.pptx", "ca-cluster.md",       "ca-ch9"),
    ("ch10", "Ch10-专用加速器.pptx",        "ca-accelerator.md",     "ca-ch10"),
]

EMU = 914400.0  # EMU per inch
PX_PER_IN = 96  # 13.33in x 7.5in == 1280 x 720 CSS px
GRID_AVAIL_W = 1280 - 120  # 页面宽减去 padding 60*2
GRID_AVAIL_H = 530         # 内容可用高度（已扣除标题与页码，留安全余量）

# 当前章的页面尺寸，由 convert_chapter 设置
PAGE_W = 13.333 * EMU
PAGE_H = 7.5 * EMU

# 实测（PDF 逐页扫描）底部内容会被裁切的极少数超密页：
# (输出 md 文件名, 该页标题, 该标题在章内第几次出现)
ULTRA_TIGHT = {
    ("ca-dlp.md", "G.4 Pascal GPU体系结构新特性", 1),
    ("ca-ilp.md", "4.5.1 基于硬件推测机制 -5 处理流程", 1),
    ("ca-memory.md", "5.2 Cache机制——三级存储系统", 2),
    ("ca-memory.md", "5.3 Cache优化——导致缺失的原因", 2),
    ("ca-multiprocessor.md", "8.3.2监听一致性协议-3MSI一致性协议-例子", 2),
    ("ca-overview.md", "1.1.4 处理器发展趋势-处理器整体发展趋势", 2),
    ("ca-overview.md", "1.1.5 关键部件发展-外部存储器", 1),
    ("ca-storage.md", "6.4 磁盘阵列 – 概述", 2),
    ("ca-storage.md", "6.4 磁盘阵列 – RAID0", 3),
    ("ca-storage.md", "6.4 磁盘阵列 – RAID4", 9),
    ("ca-storage.md", "6.4 磁盘阵列 – RAID4", 10),
    # WMF 栅格化后图片开始占位，以下线性页实测内容超页，需进一步压缩
    ("ca-cluster.md", "9.4  数据中心的效率与成本", 1),
    ("ca-ilp.md", "4.3.2 Tomasulo动态调度机制 -7 处理过程", 1),
    ("ca-ilp.md", "4.5.1 基于硬件推测机制 -4 例子1", 1),
    ("ca-overview.md", "1.2.2 计算机系统结构范畴", 1),
    ("ca-pipeline.md", "3.3.3 数据冲突", 1),
    ("ca-pipeline.md", "3.5.2 浮点流水线实例", 1),
    ("ca-storage.md", "6.3.1 可靠性概念及度量", 1),
    # 图片全部显示后仍有少量图文页贴底，一并纳入超密样式
    ("ca-dlp.md", "7.1 数据级并行", 1),
    ("ca-ilp.md", "4.3.2 Tomasulo动态调度机制 -10 循环处理", 1),
    ("ca-overview.md", "1.3.3  成本和价格-电路成本-例题1", 1),
    ("ca-pipeline.md", "3.3.4 分支冲突-降低流水线分支代价", 1),
    ("ca-pipeline.md", "3.3.5 分支预测-分支目标缓存", 1),
    ("ca-storage.md", "6.4 磁盘阵列 – 实现方式", 2),
    ("ca-storage.md", "6.5.3 网络存储系统 -5 存储集群", 1),
    ("ca-multiprocessor.md", "8.2.2互连网络结构-3静态互连网络-超立方体寻径", 4),
}

# HTML 网格页中内容略超单页容量的少数页（PDF 逐页实测）：
# 命中后注入更紧凑的网格样式与更小的图片上限。
# 若调整全局网格样式或重做 PPT，需重新逐页扫描核验这份清单。
GRID_TIGHT = {
    ("ca-ilp.md", "4.5.3 指令动态调度边界", 1),
    ("ca-memory.md", "5.3 Cache优化——导致缺失的原因", 2),
}

# 逐页扫描后仍贴底（内容下边界 y>690）的少数页：温和压图片/行距，字号不动。
# 只在命中页注入，不写成全局规则。
SOFT_TIGHT = {
    ("ca-accelerator.md", "10.2.2常见神经网络-3循环神经网络", 1),
    ("ca-accelerator.md", "10.3.3向量/矩阵指令", 1),
    ("ca-dlp.md", "G.4.5 向量体系结构、扩展指令集和GPU的异同 -4", 1),
    ("ca-multiprocessor.md", "8.2.2互连网络结构-3静态互连网络-例题", 1),
    ("ca-multiprocessor.md", "8.2.2互连网络结构-4动态网络-动态多级互连网络", 2),
    ("ca-multiprocessor.md", "8.4.2旋转锁-2旋转锁优化", 1),
    ("ca-storage.md", "6.1.2 主流存储介质 -4 其他存储介质", 1),
    ("ca-pipeline.md", "3.3.5 分支预测-分支历史表（BHT）", 1),
    ("ca-multiprocessor.md", "8.2.2互连网络结构-3静态互连网络-超立方体寻径", 4),
}

SOFT_RULES = [
    "  img { max-height: 190px !important; }",
    "  li { line-height: 1.1; margin: 0; }",
    "  .cell li { line-height: 1.1; margin: 0; }",
    "  .grid { gap: 6px; }",
    "  .grow { gap: 9px; }",
]


# ---------------------------------------------------------------- 形状遍历

def walk_shapes(shapes):
    """递归展开 group，产出 (shape, x_off, y_off) 绝对坐标偏移。"""
    def rec(shapes, ox, oy):
        for sh in shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
                rec(sh.shapes, ox + (sh.left or 0), oy + (sh.top or 0))
            else:
                yield sh, ox, oy
    yield from rec(shapes, 0, 0)


def para_text(p):
    # 转义 $：本课程内容无 LaTeX 行内公式，避免 KaTeX 把孤立 $ 当定界符
    # （HTML 网格路径会在 h() 里把 \$ 还原为 $）
    return "".join(r.text for r in p.runs).strip().replace("$", "\\$")


# ---------------------------------------------------------------- 图片

class ImageStore:
    """按内容 hash 去重保存图片。

    原 PPT 含大量 WMF 矢量图元文件（浏览器无法显示），统一用 Pillow 的
    Windows WMF handler 栅格化为 PNG；最大边 1800px，兼顾清晰度与体积。
    """

    def __init__(self, out_dir):
        self.out_dir = out_dir
        os.makedirs(out_dir, exist_ok=True)
        self._seen = {}

    @staticmethod
    def rasterize_wmf(blob):
        if PILImage is None:
            return None
        try:
            im = PILImage.open(BytesIO(blob))
            im.load()
            w, h = im.size
            scale = min(1.0, 1800.0 / max(w, h)) if max(w, h) else 1.0
            if scale < 1.0:
                resample = getattr(getattr(PILImage, "Resampling", PILImage), "LANCZOS")
                im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), resample)
            im = im.convert("RGB")
            buf = BytesIO()
            im.save(buf, format="PNG", optimize=True)
            return buf.getvalue()
        except Exception as e:
            print(f"  [warn] WMF 栅格化失败: {type(e).__name__}: {e}")
            return None

    def save(self, blob, ext, idx):
        h = hashlib.md5(blob).hexdigest()[:12]
        if h in self._seen:
            return self._seen[h]
        ext = ext.lower().replace("jpeg", "jpg")
        if ext in ("wmf", "emf"):
            name = f"img-{idx:03d}-{h}.png"
            path = os.path.join(self.out_dir, name)
            if not os.path.exists(path):
                png = self.rasterize_wmf(blob)
                if png is None:
                    name = f"img-{idx:03d}-{h}.wmf"
                    path = os.path.join(self.out_dir, name)
                    with open(path, "wb") as f:
                        f.write(blob)
                else:
                    with open(path, "wb") as f:
                        f.write(png)
            rel = f"{IMG_ROOT}/{os.path.basename(self.out_dir)}/{name}"
            self._seen[h] = rel
            return rel
        name = f"img-{idx:03d}-{h}.{ext}"
        path = os.path.join(self.out_dir, name)
        with open(path, "wb") as f:
            f.write(blob)
        rel = f"{IMG_ROOT}/{os.path.basename(self.out_dir)}/{name}"
        self._seen[h] = rel
        return rel


# ---------------------------------------------------------------- 幻灯片提取

def extract_slide(slide, store, img_counter):
    """把一页 PPT 解析成有序 block 列表（含坐标、尺寸与有效高度）。"""
    blocks = []
    for sh, ox, oy in walk_shapes(slide.shapes):
        top = (sh.top or 0) + oy
        left = (sh.left or 0) + ox
        w = sh.width or 0
        h = sh.height or 0
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            try:
                img = sh.image
            except Exception:
                continue
            try:
                px_w, px_h = img.size         # 文件真实像素比例（浏览器 height:auto 依据）
                aspect = px_h / px_w if px_w else (h / w if w else 1.0)
            except Exception:
                aspect = h / w if w else 1.0
            rel = store.save(img.blob, img.ext, img_counter[0])
            img_counter[0] += 1
            blocks.append({
                "kind": "pic", "top": top, "left": left,
                "w": w, "h": h, "eh": h, "src": rel, "aspect": aspect,
            })
        elif getattr(sh, "has_table", False) and sh.has_table:
            rows = []
            for r in sh.table.rows:
                rows.append([c.text.strip().replace("\n", "<br>").replace("$", "\\$")
                             for c in r.cells])
            blocks.append({
                "kind": "table", "top": top, "left": left,
                "w": w, "h": h, "eh": h, "rows": rows,
            })
        elif sh.has_text_frame:
            lines = []
            for p in sh.text_frame.paragraphs:
                t = para_text(p)
                if t:
                    lines.append({"lvl": min(p.level, 5), "text": t})
            if lines:
                # 文本框常远高于实际文字，按行数*字号估算有效高度，避免吞并行
                sizes = [r.font.size.pt for p in sh.text_frame.paragraphs
                         for r in p.runs if r.font.size]
                fs = (sum(sizes) / len(sizes)) if sizes else 20.0
                eh = min(h, max(1, len(lines)) * fs * 1.55 * 12700) if h else 0
                blocks.append({
                    "kind": "text", "top": top, "left": left,
                    "w": w, "h": h, "eh": eh, "lines": lines,
                })
    blocks.sort(key=lambda b: (b["top"], b["left"]))
    for b in blocks:
        b["right"] = b["left"] + b["w"]
        b["bottom"] = b["top"] + b["eh"]
    return blocks


# ---------------------------------------------------------------- 文本工具

def is_title_block(b):
    """位于页面顶部、内容短小的文本块视为标题。"""
    if b["kind"] != "text":
        return False
    if b["top"] > 0.9 * EMU:
        return False
    joined = " ".join(l["text"] for l in b["lines"])
    return len(joined) <= 60 and all(l["lvl"] == 0 for l in b["lines"])


def extract_title(block):
    return " ".join(l["text"] for l in block["lines"]).strip()


def text_width(s):
    """CJK 按全宽、ASCII 按 0.55 宽估算字符宽度。"""
    return sum(1.0 if ord(c) > 0x2E7F else 0.55 for c in s)


def h(s):
    r"""HTML 文本转义：还原 \$、保留 <br>、转义标签字符。"""
    s = s.replace("\\$", "$").replace("\v", "<br>")
    s = html_mod.escape(s, quote=False)
    return s.replace("&lt;br&gt;", "<br>")


FORMULA_CHARS = "=≈≤≥≠∝∑∏∫√×÷±→↔∈⊂⊆"


def is_formula(s):
    """识别 PPT 中以普通文本书写的公式（源稿无 OMML/LaTeX 公式）。"""
    s = s.strip(" \\$")
    if not s or len(s) > 90:
        return False
    if any(c in s for c in FORMULA_CHARS):
        return True
    return bool(re.search(r"\^|_|\\[a-zA-Z]{2,}", s))


def math_inline(t):
    """在已转义文本中把 ^ / _ 记号转成上下标（HTML 块内 KaTeX 不可用）。"""
    t = re.sub(r"\^\{?([A-Za-z0-9+\-]+)\}?", r"<sup>\1</sup>", t)
    t = re.sub(r"_\{?([A-Za-z0-9+\-]+)\}?", r"<sub>\1</sub>", t)
    return t


# ---------------------------------------------------------------- 线性排版估算

IMG_CAP = 280  # 图片显示高度上限（用 MARP 原生 ![h:] 表达，不依赖 CSS）


def img_spec(block, same_row=False, compact=False):
    """返回 (markdown, 实际显示高度 px) —— 线性路径专用。

    一律用 MARP 原生 ![w:] 约束宽度：按图片文件真实宽高比反推，使高度
    不超过 IMG_CAP。这样即使该页完全没有页内 scoped 样式，图片也不会撑破
    版面；同时避免用 ![h:] 反推宽度把超宽扁图放大到页外。
    """
    w_in, h_in = block["w"] / EMU, block["h"] / EMU
    src = block["src"]
    aspect = block.get("aspect") or (h_in / w_in if w_in else 1.0)
    if aspect <= 0:
        aspect = 1.0

    def fit(wpx):
        wpx = max(120, int(wpx))
        h = wpx * aspect
        if h > IMG_CAP:
            wpx = max(120, int(IMG_CAP / aspect))
            h = IMG_CAP
        return f"![w:{wpx}]({src})", h

    if same_row:
        wpx = max(240, min(int(w_in * 100), 560))
        if compact:
            wpx = min(wpx, 380)
        return fit(wpx)
    if w_in > 7.5:
        wpx = min(int(w_in * 96), 560 if compact else 880)
        return fit(wpx)
    wpx = max(260, min(int(w_in * 100), 400 if compact else 640))
    return fit(wpx)


def est_slide_height(title, blocks, size):
    """估算线性页在指定字号下的渲染高度（CSS px，MARP 页面 1280x720）。"""
    width_px = 1280 - 120
    h = 0.0
    if title:
        cpl = max(8.0, width_px / (size * 1.45))
        h += max(1, math.ceil(text_width(title) / cpl)) * size * 1.45 * 1.3
        h += size * 0.6
    for b in blocks:
        if b["kind"] == "text":
            for l in b["lines"]:
                cpl = max(6.0, (width_px - 28 * (l["lvl"] + 1)) / size)
                lines = max(1, math.ceil(text_width(l["text"]) / cpl))
                h += lines * size * 1.5
            h += size * 0.4
        elif b["kind"] == "table":
            rows = b["rows"]
            ncol = max(1, max((len(r) for r in rows), default=1))
            col_w = width_px / ncol
            cell_fs = size * 0.82
            for r in rows:
                cell_lines = max(
                    (math.ceil(text_width(c) * cell_fs / col_w) for c in r),
                    default=1,
                )
                h += max(1, cell_lines) * cell_fs * 1.5 + 8
            h += size
        elif b["kind"] == "pic":
            h += b.get("est_h", 300) + size * 0.4
    return h


GAIA_SIZE = 35      # gaia 主题 section 原生字号（实测 --marpit-root-font-size: 35px）
GAIA_SAFE_H = 465   # gaia 原生 padding 70px，内容可用高约 580，留足余量


def fit_font_size(title, blocks):
    """线性页：以 gaia 原生 35px 为起点递减；返回 35 表示该页无需页内样式。

    返回 <35 说明在原生字号下内容拥挤装不下，才允许在该页注入 scoped。
    """
    for size in (35, 32, 30, 28, 26, 24, 22, 20, 18, 16):
        if est_slide_height(title, blocks, size) <= GAIA_SAFE_H:
            return size
    return 16


def split_slide(title, blocks):
    """保持与原 PPT 一页对一页，不自动拆页（图文对应关系不可破坏）。"""
    return [(title, blocks)]


def table_md(rows):
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |",
           "|" + ":---:|" * width]
    for r in rows[1:]:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------- 二维网格判定

def split_columns(row, W):
    """把同一行的块按水平重叠聚类成列；叠加在图上的短标注并入所在列。"""
    row = sorted(row, key=lambda x: x["left"])
    cells = []
    for b in row:
        target, best = None, 0.0
        for c in cells:
            anchor = max(c["blocks"], key=lambda x: x["w"] * x["h"])
            ox = min(anchor["right"], b["right"]) - max(anchor["left"], b["left"])
            ratio = ox / b["w"] if b["w"] else 0.0
            if ratio > best and ratio > 0.42:
                best, target = ratio, c
        if target is None:
            cells.append({"blocks": [b]})
        else:
            target["blocks"].append(b)
    out = []
    for c in cells:
        c["blocks"].sort(key=lambda x: x["top"])
        c["left"] = min(x["left"] for x in c["blocks"])
        c["width"] = max(1, max(x["right"] for x in c["blocks"]) - c["left"])
        out.append(c)
    out.sort(key=lambda c: c["left"])
    return out


def grid_layout(blocks):
    """返回 [[cell, ...], ...] 的二维网格；不适用时返回 None。

    仅处理清晰的左右分栏 / 多图并排 / 图表并排；单列页、全宽块页、
    图上散落大量文字标注的碎页一律留给 MARP 原生 markdown。
    """
    W, H = PAGE_W, PAGE_H
    if not blocks or len(blocks) > 9:
        return None
    body = []
    for b in blocks:
        if b["w"] > 0.86 * W:          # 全宽块（通栏标题/表格/大图）
            return None
        if b["w"] * b["h"] > 0.82 * W * H:
            return None
        if b["w"] < 0.04 * W or b["h"] < 0.02 * H:
            continue
        body.append(b)
    if len(body) < 2:
        return None

    # 1) 按有效高度聚类成行
    rows = []
    for b in sorted(body, key=lambda x: (x["top"], x["left"])):
        placed = False
        for row in rows:
            ry0 = min(x["top"] for x in row)
            ry1 = max(x["bottom"] for x in row)
            oy = min(ry1, b["bottom"]) - max(ry0, b["top"])
            if oy > 0.32 * min(b["eh"], max(x["eh"] for x in row)):
                row.append(b)
                placed = True
                break
        if not placed:
            rows.append([b])
    rows.sort(key=lambda r: min(x["top"] for x in r))
    if not rows or len(rows) > 3:
        return None

    # 2) 单块短文本行（页顶小标注）并入下一行，作为该列顶部内容
    merged = []
    for i, r in enumerate(rows):
        if (len(r) == 1 and r[0]["kind"] == "text"
                and sum(len(l["text"]) for l in r[0]["lines"]) < 30
                and i + 1 < len(rows)):
            rows[i + 1] = r + rows[i + 1]
            continue
        merged.append(r)
    rows = merged

    # 3) 每行切列
    grid, any_multi = [], False
    for r in rows:
        cells = split_columns(r, W)
        if len(cells) >= 2:
            any_multi = True
        if len(cells) > 4:
            return None
        grid.append(cells)
    if not any_multi:
        return None

    # 4) 必须含图片/表格/长正文，避免把纯标注碎片误判成分栏
    if not any(
        b["kind"] in ("pic", "table")
        or (b["kind"] == "text" and sum(len(l["text"]) for l in b["lines"]) > 40)
        for r in rows for b in r
    ):
        return None
    return grid


def grid_col_widths(cells, gap=18):
    total = sum(c["width"] for c in cells) or 1
    usable = GRID_AVAIL_W - gap * (len(cells) - 1)
    return [max(120.0, usable * c["width"] / total) for c in cells]


def img_display_size(b, col_w, max_h):
    """按原稿显示宽度计算网格图片 px 尺寸，等比缩放且不超过列宽/高度上限。

    高度用图片文件真实宽高比（与浏览器 height:auto 一致），避免估算偏乐观。
    """
    w_px = b["w"] / EMU * PX_PER_IN
    aspect = b.get("aspect") or (b["h"] / b["w"] if b["w"] else 0.75)
    if w_px <= 0:
        w_px = col_w
    s = min(1.0, col_w / w_px)
    if w_px * s * aspect > max_h:
        s = min(s, max_h / (w_px * aspect))
    w = max(60.0, w_px * s)
    return w, w * aspect


def est_grid_height(title, grid, size, max_img_h):
    total = 0.0
    if title:
        cpl = max(8.0, GRID_AVAIL_W / (size * 1.45))
        total += max(1, math.ceil(text_width(title) / cpl)) * size * 1.45 * 1.3
        total += size * 0.6
    for cells in grid:
        widths = grid_col_widths(cells)
        row_h = 0.0
        for cell, cw in zip(cells, widths):
            hh = 0.0
            for b in cell["blocks"]:
                if b["kind"] == "text":
                    for l in b["lines"]:
                        cpl = max(6.0, (cw - 22 * (l["lvl"] + 1)) / size)
                        hh += max(1, math.ceil(text_width(l["text"]) / cpl)) * size * 1.4
                    hh += size * 0.25
                elif b["kind"] == "table":
                    rows = b["rows"]
                    ncol = max(1, max((len(r) for r in rows), default=1))
                    col_w = cw / ncol
                    cell_fs = size * 0.8
                    for r in rows:
                        hh += max(1, max(
                            (math.ceil(text_width(c) * cell_fs / col_w) for c in r),
                            default=1)) * cell_fs * 1.65 + 8
                    hh += size * 0.4
                elif b["kind"] == "pic":
                    hh += img_display_size(b, cw, max_img_h)[1] + 6
            row_h = max(row_h, hh)
        total += row_h + 10
    return total


def fit_grid_size(title, grid, max_img_h):
    for size in (24, 22, 20, 18, 16, 15, 14):
        if est_grid_height(title, grid, size, max_img_h) <= GRID_AVAIL_H:
            return size
    return 14


# ---------------------------------------------------------------- 网格页 HTML 渲染

def table_html(rows):
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    # 列数很多的时序表交给页内 scoped 的 table.wide 规则做 fixed 等分列宽。
    # 注意：MARP 编译会剥离所有 inline style，样式只能用 class + scoped 承载。
    wide = ' class="wide"' if width >= 8 else ""
    o = [f"<table{wide}><thead><tr>"]
    o += ["<th>" + h(c) + "</th>" for c in rows[0]]
    o.append("</tr></thead><tbody>")
    for r in rows[1:]:
        o.append("<tr>" + "".join("<td>" + h(c) + "</td>" for c in r) + "</tr>")
    o.append("</tbody></table>")
    return "".join(o)


def img_html(b, col_w=None, max_h=None):
    # inline style 会被 MARP 剥离；宽度交给 .cell img { max-width:100% } 自适应列宽
    return f'<img src="{b["src"]}" alt="">'


def render_cell(cell, col_w, max_img_h):
    """把一个列渲染为纯 HTML 片段（块之间不得有空行，否则 HTML 块会中断）。"""
    out, buf = [], []

    def flush():
        if buf:
            out.append("<ul>" + "".join(buf) + "</ul>")
            buf.clear()

    for b in cell["blocks"]:
        if b["kind"] == "text":
            for l in b["lines"]:
                t = h(l["text"])
                lvl = l["lvl"]
                if is_formula(l["text"]):
                    flush()
                    ml = f' style="margin-left:{lvl * 0.9:.1f}em"' if lvl else ""
                    out.append(f'<p class="eq"{ml}>{math_inline(t)}</p>')
                elif (len(l["text"]) <= 14 and lvl == 0
                      and not l["text"].startswith(("-", "•"))):
                    flush()
                    out.append(f'<p class="cap">{t}</p>')
                else:
                    ml = f' style="margin-left:{lvl * 0.9:.1f}em"' if lvl else ""
                    buf.append(f"<li{ml}>{t}</li>")
        elif b["kind"] == "table":
            flush()
            out.append(table_html(b["rows"]))
        elif b["kind"] == "pic":
            flush()
            out.append(img_html(b, col_w, max_img_h))
    flush()
    return "\n".join(out)


def render_grid_slide(title, grid, ultra=False, tight=False, soft=False):
    """二维分栏页：markdown 无法表达左右/多列对应，故在该页内嵌 HTML 网格。

    网格所需 CSS 一律随该页 <style scoped> 注入，不放在开篇全局 style。
    """
    max_h = 180 if tight else (215 if ultra else 390)
    size = fit_grid_size(title, grid, max_h)
    extra = list(SOFT_RULES) if soft else []
    if tight:
        size = 12
        extra += [
            "  h2 { font-size: 1.2em; }",
            "  .cell table { font-size: 0.5em; }",
            "  .grid { gap: 5px; }",
            "  .grow { gap: 8px; }",
            "  .cell ul { margin: 0 0 2px; padding-left: 1em; }",
            "  .cell li { line-height: 1.05; margin: 0; }",
            "  .cell table { font-size: 0.58em; table-layout: fixed; }",
            "  th, td { padding: 0 1px; word-break: break-all; }",
            "  .eq, .cap { margin: 2px 0; }",
        ]
    elif ultra:
        size = 14
        extra += [
            "  h2 { font-size: 1.3em; }",
            "  .cell li { line-height: 1.1; margin: 0; }",
            "  .cell table { font-size: 0.62em; table-layout: fixed; }",
            "  th, td { padding: 0 2px; word-break: break-all; }",
            "  img { max-height: 150px !important; }",
            "  .grid { gap: 7px; }",
            "  .grow { gap: 9px; }",
        ]
    lines = ['<div class="grid">']
    rules = []

    def emit(cell, cw, basis):
        # 每列一个唯一 class，列宽比例写进本页 scoped（inline style 会被剥离）
        uid = len(rules) + 1
        rules.append(f"  .w{uid} {{ flex: {basis}; }}")
        lines.append(f'<div class="cell w{uid}">')
        lines.append(render_cell(cell, cw, max_h))
        lines.append("</div>")

    for cells in grid:
        # ≥8 列的时序表若塞进分栏，其 min-content 宽会把 flex 行撑破页面；
        # 提出来作为独立全宽行，也更接近原稿跨页宽表的版式。
        is_wide = [
            any(b["kind"] == "table" and b["rows"] and len(b["rows"][0]) >= 8
                for b in c["blocks"])
            for c in cells
        ]
        normal = [c for c, w in zip(cells, is_wide) if not w]
        wides = [c for c, w in zip(cells, is_wide) if w]
        if wides and normal:
            for cw, cell in zip(grid_col_widths(normal), normal):
                lines.append('<div class="grow">')
                emit(cell, cw, f"0 0 {cw / GRID_AVAIL_W * 100:.1f}%")
                lines.append("</div>")
            for cell in wides:
                lines.append('<div class="grow">')
                emit(cell, GRID_AVAIL_W, "1 1 0")
                lines.append("</div>")
            continue
        widths = grid_col_widths(cells)
        lines.append('<div class="grow">')
        for cell, cw in zip(cells, widths):
            emit(cell, cw, f"0 0 {cw / GRID_AVAIL_W * 100:.1f}%")
        lines.append("</div>")
    lines.append("</div>")
    # 多图并排页（≥5 图）图片容易堆到页底，温和压一下高度
    if sum(b["kind"] == "pic" for r in grid for c in r for b in c["blocks"]) >= 5:
        rules.append("  .cell img { max-height: 230px !important; }")
    md = [scoped_css(size, grid=True, extra=extra + rules)]
    if title:
        md.append(f"## {title}")
    md.append("\n".join(lines))
    return "\n\n".join(md).strip()


# ---------------------------------------------------------------- 线性页渲染

def render_slide(title, body_blocks, ultra=False, tight=False, soft=False):
    """把一页内容渲染成 MARP 片段；二维分栏页改走 HTML 网格。"""
    grid = grid_layout(body_blocks)
    if grid is None:
        # 多图页（>=4 张）坐标过于零碎，行列聚类会失败；直接按 3 列排图，
        # 避免线性堆叠把图片挤到页面外，这也是原稿「多图并排」的本来形态。
        pics = [b for b in body_blocks if b["kind"] == "pic"]
        if len(pics) >= 4:
            others = [b for b in body_blocks if b["kind"] != "pic"]
            rows = []
            if others:
                rows.append([{"blocks": others, "width": PAGE_W * 0.9, "left": 0}])
            for i in range(0, len(pics), 3):
                rows.append([{"blocks": [p], "width": p["w"], "left": p["left"]}
                             for p in pics[i:i + 3]])
            grid = rows
    if grid:
        return render_grid_slide(title, grid, ultra=ultra, tight=tight, soft=soft)

    text_chars = sum(
        len(l["text"])
        for b in body_blocks if b["kind"] == "text" for l in b["lines"]
    )
    has_pic = any(b["kind"] == "pic" for b in body_blocks)
    compact = has_pic and text_chars > 120

    text_lines = []
    for b in body_blocks:
        if b["kind"] == "text":
            for l in b["lines"]:
                text_lines.append("  " * l["lvl"] + "- " + l["text"])
            text_lines.append("")
        elif b["kind"] == "table":
            text_lines.append(table_md(b["rows"]))
            text_lines.append("")
        elif b["kind"] == "pic":
            md_img, est_h = img_spec(b, same_row=False, compact=compact)
            if text_lines and text_lines[-1].startswith("!["):
                md2, _ = img_spec(b, same_row=True, compact=compact)
                text_lines[-1] += " " + md2
                b["est_h"] = 0
            else:
                b["est_h"] = est_h
                text_lines.append(md_img)
                text_lines.append("")

    body = "\n".join(text_lines).strip()

    size = fit_font_size(title, body_blocks)
    tight = size == 16 and est_slide_height(title, body_blocks, 16) > 580
    md = []
    # 只有「原生 35px 装不下的拥挤页」或命中超密清单的页才注入页内 scoped；
    # 内容稀疏的页保持纯 MARP markdown，不出现任何 <style>/HTML。
    if ultra or tight or size < GAIA_SIZE or soft:
        extra = list(SOFT_RULES) if soft else []
        if ultra:
            extra += [
                "  section { font-size: 14px; }",
                "  h2 { font-size: 1.3em; }",
                "  ul, p { margin: 0; }",
                "  li { line-height: 1.1; margin: 0; }",
                "  table { font-size: 0.62em; max-width: 100%; table-layout: fixed; }",
                "  th, td { padding: 0 2px; word-break: break-all; }",
                "  img { max-height: 120px !important; }",
            ]
        elif tight:
            extra += [
                f"  section {{ font-size: {size}px; }}",
                "  ul { margin: 0; }",
                "  li { margin: 0.1em 0; line-height: 1.25; }",
                "  table { font-size: 0.72em; margin: 0.2em auto; }",
                "  th, td { padding: 1px 5px; }",
                "  img { max-height: 270px; }",
            ]
        md.append(scoped_css(size, extra=extra) + "\n")
    if title:
        md.append(f"## {title}\n")
    md.append(body)
    return "\n".join(md).strip()


def clean_toc_name(name):
    """去掉目录条目的子标题后缀（- / —— / – 引导），保留 RISC-V 等词内连字符。"""
    name = re.split(r"——|–|—|\s+-\s*|-(?=[\d\(（])|(?<=[\u4e00-\u9fff）\)])-", name)[0]
    return name.strip(" ：:")


# ---------------------------------------------------------------- 章节转换

# ---------------------------------------------------------------- 页内 scoped 样式
# 约定：绝不在 md 开篇放全局 <style>，避免改写 gaia 主题的整体风格。
# 仅当某一页「二维分栏 / 多图并排（markdown 难复现）」或「gaia 原生字号下
# 内容拥挤溢出」时，才在该页注入 <style scoped>；scoped 只作用于当前页。
SCOPED_BASE = [
    "  ul { margin: 0; }",
    "  li { line-height: 1.35; margin: 0.2em 0; }",
    "  table { font-size: 0.82em; margin: 0.35em auto; }",
    "  th, td { padding: 2px 7px; }",
    "  img { max-height: 280px !important; object-fit: contain; }",
]

SCOPED_GRID = [
    "  .grid { display: flex; flex-direction: column; gap: 10px; }",
    "  .grow { display: flex; gap: 14px; align-items: flex-start; }",
    "  .cell { min-width: 0; }",
    "  .cell ul { margin: 0 0 5px; padding-left: 1.15em; }",
    "  .cell li { line-height: 1.28; margin: 0.12em 0; }",
    "  .cell table { font-size: 0.8em; margin: 6px 0; }",
    "  .cell th, .cell td { padding: 2px 3px; }",
    "  .cell table.wide { table-layout: fixed; width: 100%; font-size: 0.55em;",
    "                     overflow-wrap: anywhere; }",
    "  .cell table.wide th, .cell table.wide td { padding: 0 1px; }",
    "  .cell img { display: block; max-width: 100%; height: auto; margin: 0 auto; }",
    "  .cap { font-size: 0.75em; color: #46627f; margin: 4px 0; }",
    '  .eq { font-family: "Cambria Math", "Times New Roman", serif;',
    "         font-style: italic; margin: 6px 0; }",
]


def scoped_style(lines):
    """生成只作用于当前页的 <style scoped> 块。"""
    return "<style scoped>\n" + "\n".join(lines) + "\n</style>"


def scoped_css(size, grid=False, extra=()):
    """构造一页所需的全部 scoped 规则：字号/padding + 紧凑排版 +（可选）网格。"""
    head = f"  section {{ font-size: {size}px; padding: 40px 60px; }}"
    rules = [head] + SCOPED_BASE
    if grid:
        rules += SCOPED_GRID
    rules += list(extra)
    return scoped_style(rules)


def convert_chapter(pptx_path, md_path, img_dir):
    global PAGE_W, PAGE_H
    prs = Presentation(pptx_path)
    PAGE_W, PAGE_H = prs.slide_width, prs.slide_height
    store = ImageStore(img_dir)
    img_counter = [0]

    slides = [extract_slide(s, store, img_counter) for s in prs.slides]

    chapter_title = ""
    for b in slides[0]:
        if b["kind"] == "text":
            chapter_title = extract_title(b)
            break
    chapter_title = chapter_title or os.path.basename(md_path)

    # --- 目录：收集 X.Y 级节标题；无 X.Y 首页时从首个 X.Y.Z 标题推导
    toc, seen = [], set()
    for blocks in slides[1:]:
        if not (blocks and is_title_block(blocks[0])):
            continue
        t = extract_title(blocks[0])
        m2 = re.match(r"^(\d+\.\d+)\s*(?!\.)(.*)$", t)
        m3 = re.match(r"^(\d+\.\d+)\.\d+\s*(.*)$", t)
        if m2:
            num, name = m2.group(1), clean_toc_name(m2.group(2))
        elif m3:
            num, name = m3.group(1), clean_toc_name(m3.group(2))
        else:
            continue
        if num not in seen:
            seen.add(num)
            toc.append(f"{num} {name}".strip())

    out = [
        "---",
        "marp: true",
        "theme: gaia",
        "title: 计算机系统结构",
        "math: katex",
        "paginate: true",
        "---",
        "",
        f"# {chapter_title}",
        "",
        "<!-- _class: lead -->",
        "",
        "**施展**",
        "武汉光电国家研究中心 & 计算机学院",
        "华中科技大学",
        "",
        "---",
        "",
    ]

    body = slides[1:]
    if body and any(
        b["kind"] == "text" and "学习目标" in extract_title(b) for b in body[0]
    ):
        goal_lines = []
        for b in body[0]:
            if b["kind"] == "text":
                for l in b["lines"]:
                    t = l["text"].strip("【】")
                    if t and t != "学习目标":
                        goal_lines.append("- " + t)
        out.append("## 学习目标\n")
        out.append("\n".join(goal_lines))
        out.append("\n\n---\n")
        body = body[1:]

    if toc:
        out.append("## 主要内容\n")
        out.append("\n".join("- " + t for t in toc))
        out.append("\n\n---\n")

    title_seen = {}
    summary_done = False
    grid_count = 0
    for blocks in body:
        title = ""
        if blocks and is_title_block(blocks[0]):
            title = extract_title(blocks[0])
            blocks = blocks[1:]
        title_seen[title] = title_seen.get(title, 0) + 1
        ultra = (os.path.basename(md_path), title, title_seen[title]) in ULTRA_TIGHT
        gtight = (os.path.basename(md_path), title, title_seen[title]) in GRID_TIGHT
        soft = (os.path.basename(md_path), title, title_seen[title]) in SOFT_TIGHT
        if title.replace(" ", "") == "习题" and toc and not summary_done:
            out.append("## 本章小结\n")
            out.append("本章知识结构回顾：\n")
            out.append("\n".join("- " + t for t in toc))
            out.append("\n\n---\n")
            summary_done = True
        is_section = bool(re.match(r"^\d+\.\d+\s", title)) and not blocks
        for k, (t2, b2) in enumerate(split_slide(title, blocks)):
            if grid_layout(b2):
                grid_count += 1
            md = render_slide(t2, b2, ultra=ultra and k == 0,
                              tight=gtight and k == 0, soft=soft and k == 0)
            if k == 0 and is_section:
                md = "<!-- _class: lead -->\n\n" + md
            if k == 0 and t2.replace(" ", "") == "习题":
                md = "<!-- _class: lead -->\n\n" + md
            out.append(md)
            out.append("\n\n---\n")

    text = "\n".join(out).rstrip()
    if text.endswith("---"):
        text = text[:-3].rstrip()
    text += "\n"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"  -> {md_path}  ({len(slides)} slides, "
          f"{grid_count} HTML 网格页, {text.count('<style scoped>')} 页内 scoped)")


def main():
    keys = sys.argv[1:] or [c[0] for c in CHAPTERS]
    for key, pptx_name, md_name, img_sub in CHAPTERS:
        if key not in keys:
            continue
        print(f"[{key}] {pptx_name}")
        convert_chapter(
            os.path.join(PPT_DIR, pptx_name),
            md_name,
            os.path.join(IMG_ROOT, img_sub),
        )


if __name__ == "__main__":
    main()
