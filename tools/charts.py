"""Generate four static SVGs from the checked tables. Use --check for a read-only comparison."""
from pathlib import Path
from html import escape
import argparse
import json

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
INK, DIM, TEAL, RUST, LINE = "#122d3c", "#425c6c", "#006b63", "#a03f1b", "#d1dfe1"


def read(name):
    return json.loads((ROOT / "data" / (name + ".json")).read_text(encoding="utf8"))


class Plot:
    def __init__(self, height, title, subtitle, chapter, zh):
        lang = "zh-CN" if zh else "en"
        self.items = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{height}" viewBox="0 0 860 {height}" role="img" lang="{lang}" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
            f'<rect width="860" height="{height}" fill="#f7faf9" rx="12"/>',
            '<g font-family="Arial, Microsoft YaHei, Noto Sans CJK SC, sans-serif">',
        ]
        self.text(34, 39, chapter, 17, TEAL, 700)
        self.text(34, 86, title, 32, INK, 700)
        self.text(34, 121, subtitle, 20, DIM)

    def text(self, x, y, s, size=21, fill=INK, weight=400, anchor="start"):
        self.items.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')

    def rect(self, x, y, w, h, fill):
        self.items.append(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{fill}"/>')

    def finish(self):
        return "\n".join(self.items + ["</g>", "</svg>", ""])


def projects(zh):
    rows = read("03-projects")
    p = Plot(435, "报错更少，补查达标数却没有提高" if zh else "Fewer errors, no gain on the added check",
             "每组 15 份。原定验收全过，另对选帧模块追加边界检查。" if zh else
             "15 runs per arm. All passed the original checks. Frame selection got an extra test.",
             "03   /   DeepSeek Flash    ·    真实模块副本" if zh else "03   /   DeepSeek Flash    ·    Project copies", zh)
    p.text(34, 171, "做法" if zh else "Arm", 18, DIM)
    p.text(215, 171, "意外报错次数" if zh else "Unexpected errors", 18, DIM)
    p.text(654, 171, "重试" if zh else "Retries", 18, DIM, anchor="end")
    p.text(824, 171, "补查后达标" if zh else "Expanded pass", 18, DIM, anchor="end")
    for i, arm in enumerate(("base", "long", "short")):
        r = [x for x in rows if x["arm"] == arm]
        n = sum(x["errors"] for x in r)
        retries = sum(x["retries"] for x in r)
        passed = sum(x["first"] and x["extra_check"] is not False for x in r)
        y = 222 + i * 59
        p.rect(34,y-34,790,1,LINE)
        p.text(34,y, (["日常","完整修订","本机短版"] if zh else ["Usual","Full revision","Short guide"])[i],22,INK,600)
        p.rect(215,y-18,285,18,"#e4ecec")
        p.rect(215,y-18,285*n/60,18,TEAL)
        p.text(548,y,n,23,TEAL,700,"end")
        p.text(654,y,retries,23,INK,400,"end")
        p.text(824,y,f"{passed} / {len(r)}",23,INK,700,"end")
    p.rect(34,368,790,1,LINE)
    p.text(34,404,"错误按事件计，达标按交付计。条形从 0 到 60。来源见第三阶段表。" if zh else
           "Errors count events. Passes count deliveries. Bar scale 0–60. Source: 03-projects.json",17,DIM)
    return p.finish()


def changes(zh):
    pairs = read("pairs")
    n = sum(x["difference"]["total"] > 0 for x in pairs)
    net = sum(x["difference"]["total"] for x in pairs)
    p = Plot(578, f"六对中有 {n} 对增加了 token 用量" if zh else f"Token use rose in {n} of 6 pairs",
             "加规范减去原组，包含缓存输入。每个条件仅一份。" if zh else
             "Guide minus usual, including cached input. One run per condition.",
             "GPT-6.3 Astra    /    272 字中文提示" if zh else "GPT-6.3 Astra    /    272-character Chinese guide", zh)
    p.text(34,165,"任务与推理档位" if zh else "Task and effort",18,DIM)
    p.text(277,165,"−40,000",17,DIM)
    p.text(615,165,"0",17,DIM,anchor="middle")
    p.text(824,165,"变化量" if zh else "Token change",18,DIM,anchor="end")
    p.rect(614,175,2,297,"#536d77")
    for i,row in enumerate(pairs):
        task,level,_=row["base"].split("-")
        name=({"A":"查排期","B":"导出片单","C":"保留编号"} if zh else
              {"A":"Lookup","B":"Playlist","C":"Item IDs"})[task]
        label={"low":"低","high":"高"}[level] if zh else level
        delta=row["difference"]["total"]
        y=209+49*i
        p.text(34,y,f"{task}   {name}  ·  {label}",21)
        p.rect(277,y-9,381,1,LINE)
        w=delta*338/40000
        c=RUST if delta>0 else TEAL
        p.rect(615+min(w,0),y-17,abs(w),17,c)
        p.text(824,y,f"{delta:+,}",22,c,700,"end")
    p.rect(34,482,790,1,LINE)
    p.text(34,517,(f"合计 {net:+,} token。C 高档合并了命令，少一次模型请求。" if zh else
                   f"Net {net:+,} tokens. C high combined commands, saving one request."),20,INK,700)
    p.text(34,552,"同一线性刻度。无法据此推算账单。数据来自六对配对表。" if zh else
           "One linear scale. Token counts do not establish billing savings. Source: pairs.json",17,DIM)
    return p.finish()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args=parser.parse_args()
    for zh in (False,True):
        for name,func in (("projects",projects),("tokens",changes)):
            path=FIG/(name+(".zh-CN" if zh else "")+".svg")
            svg=func(zh)
            if args.check:
                if path.read_text(encoding="utf8") != svg:
                    raise SystemExit(f"Chart differs: {path.name}")
            else:
                FIG.mkdir(exist_ok=True)
                path.write_text(svg,encoding="utf8",newline="\n")
    print("Matched 4 figures." if args.check else "Wrote 4 figures.")


if __name__ == "__main__":
    main()
