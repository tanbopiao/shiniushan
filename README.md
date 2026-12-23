# shiniushan · 石牛山亿年古陆自愈康养资产包 V1.0

> 道统算子谱 · 金匮位首例实盘 ｜ 确权标识 Ω₀⊂⊙∞⊂Ω｜DID-BR-000002

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
金匮（档案快照冷备，只增不覆盖）的第一个业务实体案例：

- **六大类 26 项资产**：核心文档（踏勘作业手册、全域价值推演报告、双版终稿白皮书）3 份；关键帧视觉资产 10 张；短视频封面 3 张；招商 PPT 配图 3 张；商用海报延展 6 张；归档确权信息（SHA256 哈希 + 资产目录索引）。
- **确权方式**：逐件 SHA256 哈希入册，锁档状态 FINAL_LOCKED。
- **归档位置**：资产原件与哈希清单存于宗源侧云盘归档体系（六类目录 26 项全数入库）；本仓为占位与口径页，目录结构与确权方式以此为准。

**生长法度**：遵元法第四条「只增不覆盖」，锁档资产不再改写，版本只增。
**证据边界**：云盘侧 26 项归档与哈希清单为宗源侧完成之归档记录；本仓可验证者为目录结构与确权口径说明。

## Usage

本仓为文档/设计稿集合，无需安装，直接浏览文件即可。

## 确权校验器（V1.0，加法式新增）

锁档资产一字未动，仅新增两件机器可读工具，使「逐件 SHA256 哈希入册」的口径可执行：

- `assets_manifest.template.json`：六类 26 项确权清单模板（schema `shiniushan-manifest/1.0`），只定结构与口径；哈希值以宗源侧云盘归档清单为准，本模板不代替、不伪造。
- `verify_manifest.py`：确权校验器（Python >= 3.7 标准库，零依赖）——结构校验（六类/计数/哈希格式）＋`--verify-dir` 逐件哈希复核（缺失/多余/篡改逐条列出，退出码非零）；只读清单与资产，绝不改写被锁档文件。

```bash
python3 verify_manifest.py assets_manifest.template.json            # 结构校验
python3 verify_manifest.py 清单.json --verify-dir 资产根目录         # 哈希复核
python3 -m unittest discover -v                                     # 10 项测试
```

证据边界不变：本工具校验的是「交给它的清单与文件」，不声称持有 26 项资产本身。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is shiniushan?**
shiniushan · 石牛山亿年古陆自愈康养资产包 V1.0 (shiniushan) — 金匮（档案快照冷备，只增不覆盖）的第一个业务实体案例：. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 verify_manifest.py assets_manifest.template.json            # 结构校验
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
