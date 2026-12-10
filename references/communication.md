# 沟通、样片与确认

在第一次剪辑、改风格、用户对效果不确定时读取。已有明确偏好直接沿用；本次指令优先于项目选择、个人偏好和默认 A。单纯看过某个样片不改变长期默认。

## 先推荐一版

先判断开球集锦、整洞记录或精选。只有答案会改变事实、故事结构或交付范围时才询问：整洞还是精选、缺片/成绩、球洞定位歧义。其他选择先使用已确认偏好和推荐值，不让用户填写编码器、帧率、透明度问卷。

用一句话说明拟做的效果：“保留每杆和推杆结果，沿用原色原声与雾白；先看开球和推杆的样片。”新风格只做一个推荐，用户需要比较时在同一素材上增加一个方案。不要先导出多套完整高清片。

## 让样片先于批量工作

先核对代表片段的真实击球、结果和需要展示的球位，再用 [预览与复用工具](preview-and-reuse.md) 从原片生成样片，无须先建立整片高清母版或跟踪所有杆。整洞样片覆盖全挥杆和短杆/推杆；不为凑 6–12 秒而截断滚动结果。

首先展示真实静态帧或短视频，说明这次只需看“节奏、图形遮挡、信息多少”。静态帧应从实际渲染样片取帧，保证与成片使用同一套布局。尚未核实的球位不画假轨迹；未知成绩不填示例真值。

- 新风格/新布局：得到样片反馈后才批量制作。
- 用户仅说“看看冰蓝”：完成预览即可，不能理解为要求全片导出。
- 用户明确“沿用上一版直接做”：Agent 检查技术样片后继续，不重复要求选择或批准。
- 等待反馈时可盘点其余素材、核对事实；不要提前批量完成可能因样式调整返工的渲染。
- 低清样片确认布局和节奏；原分辨率球位、HLG 色彩和最终原声检查仍须完成。不支持 HDR 的显示端不能作为颜色结论。

## 自然语言修改

| 用户表达 | 应采取的操作 | 保留的边界 |
| --- | --- | --- |
| 清爽一点 | 减少常驻卡片/进度条、缩短展示区间；可建议仅开球显示地图 | 不静默改变成绩或原片颜色 |
| 节奏快一点 | 去等待、缩短正式起杆前冗余，先重做受影响样片 | 保留收杆和球的结果；整洞与精选的取舍需明确 |
| 轨迹明显些 | 比较已有 A/B/D 的可见性；细调需验证渲染器确实支持 | 不自动增加预测段；当前 CLI 无线宽参数，不能声称已调线宽 |
| 地图挡住了 | 调整 `hole_map.corner`，联动卡片 `x/y/width` 避让 | 同洞位置固定，所有镜头检查人物与球路 |
| 地图只在开球显示 | 只在该洞开球的图形区间保留 `hole_map` | 其他图形与比分来源不变 |
| 照这样做后面 | 固定当前项目的样式配置，复用源片分析进入制作 | 不自动改长期偏好，不代替成绩确认 |
| 太慢了 | 根据上下文判断播放节奏或处理耗时；不明确时只区分这两者 | 不盲目剪掉动作 |

只修改用户指向的维度；修改后给一个局部对比。切点改变后重算图形时机，但可复用源片球位；换模板/地图角落不重找球。素材/坐标变换改变则重新核对相应分析。

## 一次教会一个可复用技巧

首次遇到相关功能时，用一句效果解释和一句指令示例，例如：“短尾方便看球，也少遮挡画面。下次可以直接说‘只保留短尾，关闭记分卡’。”地图拥挤时提示“只在开球显示球洞图”；推杆结果缺失时提示下次录到停球/入洞。熟悉后不重复讲，不在每轮堆功能列表。

## 记录确认范围

在当前任务记录中保存 `preview_id`、`style_id`、用户原话、确认范围（本项目/明确长期）、未解决事实和确认时间。工具生成的 `style_confirmation: pending` 不是用户批准。只有实际回复或已明确的沿用授权才能记录确认；记录不是新的授权来源。

用户说“可以”只确认刚展示的版本。后续改样式或节奏应更新样片；仅修正已确认的事实，不要求用户重新选择颜色。最终渲染使用样片的 `style.json` 与同一渲染器；从最新剪辑清单重算图形时机。正式出片前核对当前配置与确认范围一致。

## English

Use current instructions, then confirmed project choices, saved user preferences and default A. Recommend one concrete look before asking about technical settings. Ask only about material choices or unresolved facts. For new looks, review representative real shots and show a source-based preview before full-batch tracking and high-resolution rendering. Full-hole previews include a full swing and short-game outcome; retain complete rolls. A request to “see Ice Data” requests a preview. Explicit reuse of an approved look permits proceeding after a technical pilot without another approval question.

Translate “cleaner” into fewer or shorter-lived graphics, “faster pacing” into less dead time, “map in the way” into a consistent corner change with card clearance, and “map on tee shots only” into timed map visibility. Preserve real outcomes and verified scores. Current tools do not expose arbitrary trail-width controls; compare supported styles or implement and verify the requested parameter before claiming it changed. “More visible” never authorizes prediction. Disambiguate playback pace versus processing speed when context does not settle “too slow”.

Give at most one relevant usage tip on first encounter, then stop repeating it. Show changed regions, reuse reviewed source coordinates and update timeline mappings. Record the actual user's acceptance with the exact preview/style IDs and scope. A generated pending receipt is not acceptance. Existing explicit reuse instructions remain valid. Keep score/identity confirmation separate from styling, and use the same style configuration and renderer for preview and final output. Proxies approve layout/rhythm; native-resolution ball/HDR and final audio checks remain required.
