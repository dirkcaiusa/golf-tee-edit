# 沟通、样片与确认

在第一次剪辑、改风格、用户对效果不确定时读取。已有明确偏好直接沿用；本次指令优先于项目选择、个人偏好和默认 A。单纯看过某个样片不改变长期默认。

## 先看素材，再让用户选方向

用户只需提供素材和大致用途，不需要先说出“保留反应”等剪辑要求。先沿用已有审查记录，粗看画面并听可用原声，主动找出适合的方向；不要在看素材前只丢出“想怎么剪”的问题。

1. **低成本浏览。** 检查拍摄顺序和素材覆盖，用低频接触表看动作、结果、人物转身/互动和重复等待；重点复核开头、击球前后与结尾。先听这些窗口的原声，留意口述目标、对话、笑声、叹息、击球声及其发生的镜头；必要时才局部转写，不默认先全量转写或逐帧跟踪所有球。
2. **把线索与猜测分开。** 保存源片、帧/时间区间、实际看见或听见的内容、核对状态。看见转身不等于兴奋，音量峰值不等于笑声或击球，说话也未必属于画面中这位球员；结合前后镜头核实。不清楚的词不填成字幕，不把反应当作进球或成绩证据。宿主无法听音/转写时，标明这部分未核对，先用画面支持的方向，不要求用户代做分析，也不声称已分析语音。
3. **给 2–3 个有依据的方向。** 用“方向名称 → 素材依据 → 成片感觉与主要取舍”各一句，最推荐的放第一项。区别应是内容重点、节奏或完整性，不只是 A/B/D 配色。无需让用户选择帧数、反应时长等术语；用按钮、编号或一句话即可选择。只支持一个方向时说明原因，不硬凑三个；仅有开球就不推荐完整一洞。
4. **选方向后做一个短样。** 从支持该方向的代表镜头生成小样，再确认节奏和布局。保留什么反应、在哪里切，由 Agent 根据素材和所选方向主动判断；用户只需判断感觉是否合适。用户明确“你来定”则采用推荐方向继续；仅选择方向不等于批准尚未展示的样式，只有“沿用上一版直接做”等授权才可跳过再次样式确认。

例如，**确实核对到完整逐杆、长推结果和清楚互动**时，可以提供：“完整实战（推荐）——看清每杆如何推进，保留推杆结果”；“紧凑实战——每杆仍保留，进一步压缩无信息的准备和等待”；“轻松现场感——围绕已核实的互动，让现场声音和人物动作多留一点”。实际推荐必须引用本次素材中的具体线索；没有互动证据就删去第三项，不能把此例原样当作分析结论。

已有明确方向或“照上一版做”时直接沿用，不每次重开选择；仅在素材不支持或改变交付范围时说明取舍并询问。事实缺口（漏拍/成绩/球洞身份）另行核对，不用选风格代替事实确认。沿用已选颜色与原声偏好；推荐音乐、慢放或删除真实击球须明确说明并取得对应选择。不要先导出多套完整高清片。

## 先让观众知道看什么

根据素材支持的方向和用户选择组织故事：整洞实战看逐杆进展和结果；单杆亮点看这一次动作与结果；轻松趣味看真实失误、人物动作或反应。从整洞改成精选、会删掉真实击球时说明范围差异。人物片可以保留有意思的准备动作，不套用“必须两秒内击球”。

用户要叙事/传播优化时，先在第一段真实镜头的既有 `shot_label` 中试一句短提示，不另加片头，不延长视频。已确认的挑战、口述目标可用原意；未知意图用“这一洞怎么打？”等中性问题，或只保留洞号/Par。不能由最终成绩倒推“这一推保帕”，不能编造距离、难度、挑战或必进承诺。记录提示的依据和显示区间，中文/英文按本次交付语言，成绩仍在结果确认后出现。

结果和人物反应由 Agent 主动从素材中判断：先保留收杆、球的真实结果及结束确认；再结合已核实的动作、原声、上下文和所选方向，选择有意义的一小段，内部标记 `reaction_end_frame`，无需用户先点名要求。没有拍到就说明，没有有意义的反应就不延长。不能拿另一杆的笑声、表情或落点拼成这杆的结果。人物走近镜头时重新检查遮挡；可在成绩已读清后提前结束图形，让真实反应继续，不为保留卡片而裁掉人物。

## 让样片先于批量工作

先完成方向所需的粗分析和选择，再精查代表片段的真实击球、结果和需要展示的球位，用 [预览与复用工具](preview-and-reuse.md) 从原片生成样片，无须先建立整片高清母版或跟踪所有杆。整洞样片覆盖全挥杆和短杆/推杆；互动方向应包含支持推荐的真实互动。用户需要比较效果时才增加第二个短样，不把每个方向都做一遍全片。不为凑 6–12 秒而截断滚动结果。

首先展示真实静态帧或短视频，说明这次只需看“节奏、图形遮挡、信息多少”。静态帧应从实际渲染样片取帧，保证与成片使用同一套布局。尚未核实的球位不画假轨迹；未知成绩不填示例真值。

修改哪个部分就预览哪个部分：开头提示要包含开头，结果/反应要包含对应结尾；多机位结果须包含相关片段。用 `--review-clips` 将受影响镜头加入代表样片，工具保持原顺序、去重并重新映射成绩时机。一次只比较一个维度；样片只选了部分杆时明确标为选段，不冒充整洞。记录本次具体改动与需查看的时间段，不能仅看一张开球静帧确认结尾节奏。

- 新风格/新布局：得到样片反馈后才批量制作。
- 用户仅说“看看冰蓝”：完成预览即可，不能理解为要求全片导出。
- 用户明确“沿用上一版直接做”：Agent 检查技术样片后继续，不重复要求选择或批准。
- 等待反馈时可盘点其余素材、核对事实；不要提前批量完成可能因样式调整返工的渲染。
- 低清样片确认布局和节奏；原分辨率球位、HLG 色彩和最终原声检查仍须完成。不支持 HDR 的显示端不能作为颜色结论。

## 看过推荐或样片后的自然语言反馈

下表是对用户自发反馈的处理方式，不是要求用户学会后才能开始剪辑。“更自然一点”“第二个”“你推荐的就行”也应结合刚展示的选项理解，不逼用户复述具体剪辑操作。

| 用户表达 | 应采取的操作 | 保留的边界 |
| --- | --- | --- |
| 清爽一点 | 减少常驻卡片/进度条、缩短展示区间；可建议仅开球显示地图 | 不静默改变成绩或原片颜色 |
| 节奏快一点 | 去等待、缩短正式起杆前冗余，先重做受影响样片 | 保留收杆和球的结果；整洞与精选的取舍需明确 |
| 开头更吸引人 | 在首个实拍镜头试一句有依据的目标或中性问题，保留有信息的动作 | 不编造挑战，不提前揭晓成绩，不自动加音乐/慢放 |
| 最后反应留住 | 核对原片，保留选定反应至 `reaction_end_frame`，把结尾加入样片 | 不从别的击球借反应，不用反应替代球的结果 |
| 让我看清球去了哪 | 检查完整滚动、现有结果机位和可核实球位，再调整切点 | 不把球洞图当实际球位，不凭空生成落点 |
| 轨迹明显些 | 比较已有 A/B/D 的可见性；细调需验证渲染器确实支持 | 不自动增加预测段；当前 CLI 无线宽参数，不能声称已调线宽 |
| 地图挡住了 | 调整 `hole_map.corner`，联动卡片 `x/y/width` 避让 | 同洞位置固定，所有镜头检查人物与球路 |
| 地图只在开球显示 | 只在该洞开球的图形区间保留 `hole_map` | 其他图形与比分来源不变 |
| 照这样做后面 | 固定当前项目的样式配置，复用源片分析进入制作 | 不自动改长期偏好，不代替成绩确认 |
| 太慢了 | 根据上下文判断播放节奏或处理耗时；不明确时只区分这两者 | 不盲目剪掉动作 |

只修改用户指向的维度；修改后给一个局部对比。切点改变后重算图形时机，但可复用源片球位；换模板/地图角落不重找球。素材/坐标变换改变则重新核对相应分析。

## 用效果解释带用户理解

先说推荐理由和效果，例如：“这段长推的结果完整，留到球停下会更容易看懂这一杆。”让用户在比较中理解技巧；不把“下次请说某句指令”当作交付结尾的固定动作，也不要求用户发现素材里的可用反应。用户主动问怎么调时，再给一个相关的说法或简单选择。熟悉后不重复讲，不在每轮堆功能列表。

拍摄建议优先补真实结果和自然反应，不要求为剪辑重演入洞。一次只解释与当前选择相关的一件事。

## 记录确认范围

在当前任务记录中保存素材线索/未核对项、提出的方向及其依据、推荐项、用户实际选择，再记录 `preview_id`、`style_id`、用户原话、确认范围（本项目/明确长期）、未解决事实和确认时间。方向选择与样片确认分开；工具生成的 `style_confirmation: pending` 不是用户批准。只有实际回复或已明确的沿用授权才能记录确认；记录不是新的授权来源。

用户说“可以”只确认刚展示的版本。后续改样式或节奏应更新样片；仅修正已确认的事实，不要求用户重新选择颜色。最终渲染使用样片的 `style.json` 与同一渲染器；从最新剪辑清单重算图形时机。正式出片前核对当前配置与确认范围一致。

## English

Start with the footage, not a request for editing vocabulary. Reuse existing analysis, scan low-frequency contact sheets and listen to available audio around setup, impact and the ending. Look for shot coverage, visible outcomes, interactions, spoken goals and clearly heard reactions. Transcribe only useful windows when needed; do not start with full transcription, full-batch tracking or multiple complete renders. Save source/time ranges and observed/heard evidence separately from interpretation. Turning around does not establish excitement, and a volume peak does not establish laughter or impact. Check attribution and context; ambiguous words do not become subtitles or scoring evidence. If the host cannot hear/transcribe audio, record that gap and recommend visually supported directions without pretending to have analyzed speech or asking the user to do the analysis.

When intent is open, offer two or three evidence-backed directions, with one recommendation first. Each option states its name, specific source cue, resulting feel and material tradeoff in plain language. Differences concern story, pacing or completeness, not just template colors. Do not fill a fixed menu: tee-only footage cannot support a complete-hole record; an interaction-led option needs verified interaction. One viable direction is enough when evidence is limited. The user can select a button, number or a short reply. Preserve an explicit direction or approved prior approach; ask again only for unsupported intent or material scope changes. Keep factual confirmation separate. Explain any proposed music, slow motion or removal of real strokes and obtain that choice instead of changing defaults silently.

After the direction is selected, review representative shots more closely and produce one short preview, including the cues that motivated the recommendation. Only add a comparison sample when useful/requested. The agent decides which meaningful genuine reactions to retain from the footage and selected direction; the user need not ask to “keep the reaction.” A “you decide” instruction permits using the recommendation, while choosing a direction alone does not approve an unseen look. Existing explicit reuse authorization still applies. Full-hole records retain every stroke and outcome; highlights identify omissions. Interesting preparation can be the opening hook; do not impose a universal two-second impact rule.

For requested narrative/social optimization, try one brief prompt in the existing first-shot `shot_label`, over real footage with no added title card or duration. Use a verified spoken goal/challenge or a neutral question such as “How does this hole play out?”; otherwise keep hole/par only. Record its evidence and display interval. Never infer intent from the final score, invent distance or promise a result. Keep final scores hidden until their confirmed result. Proactively select meaningful reactions supported by the chosen direction, mark their source-frame `reaction_end_frame`, and never substitute another shot's reaction or landing.

Use current instructions, then confirmed project choices, saved user preferences and default A. Direction choices do not require another color/settings questionnaire. For new looks, show a source-based preview before full-batch tracking and high-resolution rendering. Full-hole previews include a full swing and short-game outcome; retain complete rolls. A request to “see Ice Data” requests a preview. Explicit reuse of an approved look permits proceeding after a technical pilot without another approval question.

Translate “cleaner” into fewer or shorter-lived graphics, “faster pacing” into less dead time, “map in the way” into a consistent corner change with card clearance, and “map on tee shots only” into timed map visibility. Preserve real outcomes and verified scores. Current tools do not expose arbitrary trail-width controls; compare supported styles or implement and verify the requested parameter before claiming it changed. “More visible” never authorizes prediction. Disambiguate playback pace versus processing speed when context does not settle “too slow”.

Treat specific phrases as optional feedback, never prerequisites. Translate “keep the reaction” into a reviewed reaction endpoint and an ending preview; “show where the ball went” into a complete roll or verified existing result angle, never a fabricated landing. Add affected clips with `--review-clips`, including every camera segment needed to understand the change. Label excerpts as excerpts, compare one dimension at a time, and identify what changed and where to look. An opening still cannot approve an edited ending. Recheck clearance when the golfer approaches the camera: end graphics after the score is readable and let the reaction continue, rather than cropping the golfer. Suggest recording outcomes/reactions rather than reenacting them.

Explain one choice through its effect so the user learns from the comparison; give a command example only when helpful/requested, not as a recurring assignment to the user. Show changed regions, reuse reviewed source coordinates and update timeline mappings. Record evidence/gaps, proposed directions, the recommendation and actual direction choice separately from preview/style acceptance and scope. A generated pending receipt is not acceptance. Existing explicit reuse instructions remain valid. Keep score/identity confirmation separate from styling, and use the same style configuration and renderer for preview and final output. Proxies approve layout/rhythm; native-resolution ball/HDR and final audio checks remain required.
