import os
import argparse
from typing import List, Dict


DEFAULT_SUMMARY = (
    "陈浪重生2014，记忆就是行走的提款机，股市期市货币不崩。真正让他驻足的，是几位优雅独立、各怀故事的成熟女性。"
    "她们是精明的商业合伙人，也是藏着欲望与算计的情感谜题。始于利益捆绑，陷于成年人的张力拉扯，忠于现实抉择。"
    "这场无纯爱套路的都市高阶博弈，才刚刚开始。"
)


def ensureDir(path: str) -> None:
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)


def writeFile(path: str, content: str, append: bool = True) -> None:
    mode = "a" if append else "w"
    with open(path, mode, encoding="utf-8") as f:
        f.write(content)


def fixedTitles() -> List[str]:
    return [
        "重启窗口：记忆化作套利引擎",
        "试探合约：顾清苓的风控问卷",
        "红线与灰度：林芷的底线游戏",
        "通路与筹码：秦微的资源置换",
        "权责矩阵：利益捆绑的成文规则",
        "围猎开局：旧资本的并购试压",
        "套保网络：现金流与波动的平衡",
        "信任质押：违约边缘的签名页",
        "破局窗期：去杠杆与流动性防线",
        "止盈未尽：盈利共享与情感界限",
    ]


def clampToLength(text: str, target_len: int, filler: str) -> str:
    t = text.strip()
    if len(t) >= target_len:
        return t[:target_len]
    buf = [t]
    while len("".join(buf)) < target_len:
        remain = target_len - len("".join(buf))
        segment = filler if len(filler) <= remain else filler[:remain]
        buf.append(segment)
    return "".join(buf)


def buildChapterDirectoryContent(summary: str) -> List[str]:
    base = [
        "陈浪以重生记忆拆解政策与周期窗口，先用小仓验证，再以期现、股指同步套利拿到第一笔可复现现金流。",
        "顾清苓抛出里程碑、收益分层与回撤止损三项条款，要求资金透明与信息回溯，小额联单测试互信与执行力。",
        "林芷设定杠杆、集中度与流动性红线，同时给出特殊行情灰度通道，在合规与效率之间形成可控的弹性空间。",
        "秦微以渠道与公关置换席位与报价，打通通路，补齐话语权与筹码，联盟外部影响力初步成形并开始试运转。",
        "三人签署合伙协议，用权限矩阵与否决权捆绑利益，确定定价权、风控联签与兜底责任，边界与分工被写入文本。",
        "旧资本以并购与舆论围猎试压，陈浪用延迟披露与错位出手反制，裂缝显现，联盟进入压力测试与关系重估阶段。",
        "期现对冲、指数组合与海外币锚三线并行，构建现金流底盘与收益振幅的套保网络，在稳健与进取之间动态平衡。",
        "一次边缘违约触发信任质押，顾清苓要求连带责任加注，林芷提高阈值，秦微换到关键席位，交易结构被微调。",
        "政策与情绪形成短窗，联盟选择去杠杆与防挤兑，模型与人心分歧增大，统一执行与风险偏好遭遇真实考验。",
        "盈利共享与情感止盈被摆上桌面，续约签下开放条款，界限更清晰，联合作战继续迭代，博弈未完待续。",
    ]
    return [clampToLength(x + summary[:80], 300, summary) for x in base]


def buildChapterCoreContent(summary: str) -> List[str]:
    base = [
        "他以资金分层与仓位节律控制波动率，用复盘记忆锁定执行清单，将现金流曲线铺成可重复的路径与底盘。",
        "她以试探合约压测稳健度，在里程碑与止损回撤的约束中检验透明度，互信从小单到联单逐步加深。",
        "红线为底线，灰度为弹性，阈值随行情自适应，合规与效率在可控空间里交错，风险敞口得到量化。",
        "资源置换与通路搭建让席位与报价可期，话语权与筹码融合，外部影响力成为穿越不同场域的桥梁。",
        "权限矩阵形成清晰责权边界，否决权保证关键环节稳态，兜底责任避免系统性失控，联签机制提升质控。",
        "并购与围猎制造噪音与压力，延迟披露与错位出手化解预期差，裂缝暴露人性与信任的磨损。",
        "三线套保构建稳健底盘，收益振幅在边界内波动，稳中求进的节律成为联合作战的共识。",
        "违约边缘让信任显性化，连带与阈值的重新标定，席位与结构的微调，风险与收益再平衡。",
        "短窗里的去杠杆与防挤兑考验统一执行，人心与模型的偏差被纳入对策，风险偏好重新刻度。",
        "共享与止盈剥离情感噪音，开放条款为迭代留白，界限清晰，博弈继续，现实抉择为主线。",
    ]
    return [clampToLength(x + summary[:80], 300, summary) for x in base]


def buildBlocks(titles: List[str], dirs: List[str], cores: List[str]) -> Dict[str, str]:
    assert len(titles) == 10 and len(dirs) == 10 and len(cores) == 10
    novel_lines = []
    core_lines = []
    for i in range(10):
        novel_lines.append(f"第{i + 1}章 {titles[i]}\n")
        novel_lines.append(dirs[i] + "\n\n")
        core_lines.append(f"第{i + 1}章 {titles[i]}\n")
        core_lines.append(cores[i] + "\n\n")
    return {"novel": "".join(novel_lines), "core": "".join(core_lines)}


def run(summary: str, base_dir: str, append: bool) -> Dict[str, str]:
    titles = fixedTitles()
    dir_contents = buildChapterDirectoryContent(summary)
    core_contents = buildChapterCoreContent(summary)
    blocks = buildBlocks(titles, dir_contents, core_contents)
    novel_dir = os.path.join(base_dir, "novel")
    core_dir = os.path.join(base_dir, "novelcore")
    ensureDir(novel_dir)
    ensureDir(core_dir)
    novel_path = os.path.join(novel_dir, "novel.txt")
    core_path = os.path.join(core_dir, "novelcore.txt")
    writeFile(novel_path, blocks["novel"], append=append)
    writeFile(core_path, blocks["core"], append=append)
    return {"novel_path": novel_path, "core_path": core_path}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", type=str, default=DEFAULT_SUMMARY)
    parser.add_argument("--base-dir", type=str, default=os.getcwd())
    parser.add_argument("--mode", type=str, choices=["append", "overwrite"], default="append")
    args = parser.parse_args()
    append = args.mode == "append"
    paths = run(args.summary, args.base_dir, append)
    print("novel:", paths["novel_path"])
    print("novelcore:", paths["core_path"])


if __name__ == "__main__":
    main()
