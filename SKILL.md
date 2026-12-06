---
name: golf-tee-edit
description: >-
  Edit golf tee-shot videos: sort by capture time, remove practice swings, keep setup
  through the full finish, and export clean and fading ball-trail versions with visual
  review. 高尔夫开球精剪：按拍摄时间整理，去空挥，保留正式准备至完整收杆；输出原色原声与白色渐隐短尾轨迹版，需逐帧复核。
license: MIT
metadata:
  author: dirkcaiusa
  version: "0.1.0"
  homepage: https://github.com/dirkcaiusa/golf-tee-edit
  compatibility: 需要能读取本地视频、逐帧审查并执行命令的 Agent。附带 Swift 渲染脚本仅适用于 macOS；需要 Xcode Command Line Tools、FFmpeg、Python 3、NumPy 和 SciPy。
---

# Golf Tee Edit · 高尔夫开球剪辑

[English instructions](#english) · [中文说明](#默认剪法)

把用户提供的原片剪成可交付的开球集锦。默认风格为**原色原声 + C 版白色渐隐短尾**；用户当次要求和已经确认的偏好优先。

本技能提供剪辑方法、逐帧复核规范和本地渲染工具。附带脚本**不包含自动找球模型**；轨迹坐标需要由具备视觉能力的 Agent 或人工核对。开始前确认能读取原片、检查视频帧并运行所需工具；缺少这些能力时说明限制，不声称已经完成剪辑或跟踪。

没有提供原片路径时先请用户指定；文件不存在或无读取权限时请用户修正路径或授权访问。工具、依赖或宿主本地执行权限不足时说明具体缺项并引导配置，不能编造素材、跟踪点或成功结果。本技能本身不需要账号凭据；宿主要求的权限按宿主流程处理。

## 默认剪法

- 按媒体内嵌拍摄时间排序，结合画面核对；文件编号只是辅助，文件修改时间不是拍摄时间。
- 去掉空挥、走位、等待和重复镜头。每杆从正式起杆前约 **1 秒**开始，到完整收杆、站稳为止。逐杆决定终点，不强行剪成统一时长。
- 保留原构图、原速、原色和现场声音。默认不加滤镜、调色、标题包装、进度条、音乐或音量标准化。
- 默认交付无轨迹版和 C 版；用户只要其中一种时按要求交付。C 版为白色短尾，约 **0.45 秒**历史尾迹逐渐淡出，带轻微暗边以适应天空背景。
- 轨迹头部跟随当前可见球心。只有球被遮挡、出画或无法可靠辨认，且用户允许估计延长时，才根据先前运动估计；重新看见球后恢复实测跟踪。未获允许时在最后可靠位置结束并淡出。是否在成片标注估计段按用户要求处理，工作记录始终保留状态，不得声称估计段是精确实测。
- 不固定杆数、洞号、球场、日期、分辨率或源文件命名。本次输入有几杆就核实几杆，不把一次成功案例的 17 杆复制成规则。

## 工作流程

1. **盘点素材。** 用 `ffprobe` 读取拍摄时间、时长、帧率、分辨率、旋转、色彩标签和音轨。核对缺片、重复开球和已经剪过的合集；哈希只能发现逐字节重复，不能排除重新编码后的重复内容。发现会影响杆数或顺序的真实歧义时，完成可独立判断的部分再询问，不编造洞号。
2. **找正式击球并精剪。** 先看低频接触表，再逐帧查看候选击球前后。把球离开球座作为核心证据；挥杆声、草屑和杆头经过只能辅助。按 [剪辑与跟踪检查](references/editing-and-tracking.md) 保存每杆的起杆、击球和收杆证据及剪辑点。
3. **建立干净母版。** 先完成无字幕、无轨迹的画面剪辑。混合帧率、旋转或色彩空间先单独处理并检查；不要把 SDR 直接标记为 HDR。macOS/iPhone HLG 可使用 [渲染与文件约定](references/rendering.md) 中的已验证脚本。
4. **做球位跟踪。** 从正式击球开始到该段结束逐帧检查，而不是只找前几个点就提前外推。检测器仅提供候选；复核球心、高光偏移、树线、帽子和球杆遮挡。保存每帧的 `observed` / `manual_observed` / `predicted` 状态，渲染坐标从这份记录生成。
5. **合成和原声。** 使用用户已选样式；无额外要求时采用 C 版，不必先做多套候选。先用一两杆验证新素材的颜色、坐标和声音，再导出全片。把各原片精确裁出的 PCM 连成连续音频后统一编码，避免逐段 AAC 拼接造成延迟累积。
6. **完成验证再交付。** 检查每杆无空挥、准备约一秒、收杆完整、跟球位置和遮挡恢复；技术检查覆盖全片解码、帧数/时长、色彩与原声同步。用绝对路径提供可播放成片，报告实际时长与版本。未经要求不发布或上传。

## 复用工具与能力边界

- [scripts/native_cut.swift](scripts/native_cut.swift)：macOS 原生 HEVC 画面精剪；同帧率、同几何与同色彩的素材使用，音频另行拼接。
- [scripts/render_c.swift](scripts/render_c.swift)：将 C 尾迹合成到已摆正的 HLG 母版；坐标尺寸、画面尺寸和整数帧率可变。**它是渲染器，不是自动找球模型。**
- [scripts/finish_audio.py](scripts/finish_audio.py)：按剪辑点裁原声、连接 PCM、统一编码并封装。
- [scripts/verify_export.py](scripts/verify_export.py)：检查完整解码、帧数、色彩标签、切点画面差异和逐杆音频同步；不替代画面审查。

工具的输入、调用方法和支持范围见 [渲染与文件约定](references/rendering.md)。脚本不支持的素材使用合适的剪辑器或针对性转换流程，先验证颜色和时序再继续，不能靠改标签绕过检查。

如果用户另行要求抖音/TikTok 热门样式或传播优化，再研究当前可访问的真实案例并注明来源。访问受限时区分官方样式参考与已核实的热门作品。不把“2 秒跳出率低于 30%”当作剪辑能够保证的结果；标题、音乐和其他包装以用户要求为准。

## English

Turn the user's golf tee-shot footage into a finished edit, with an optional ball trail. The default is **original framing, speed, color and on-course sound**, plus a **short, fading white trail (style C)**. Follow the user's current choices when they differ from these defaults.

This skill provides editing instructions, visual review criteria and local rendering tools. **It does not include an automatic ball detector.** An agent with vision capabilities or a human must verify the actual shots, edit points and ball coordinates. Confirm access to the footage, video frames and required local tools before editing. If inputs or permissions are missing, request the specific missing item; do not invent footage, tracking data or successful results.

### Editing and tracking rules

- Order shots by embedded capture time and verify the sequence visually. Filenames and filesystem modification times are supporting clues, not reliable capture timestamps. Check duplicate shots and previously edited compilations; matching hashes identify identical files, not every duplicate scene.
- Remove practice swings, walking, waiting and duplicate footage. Keep approximately **one second before the real takeaway through the full finish**, with the golfer settled. Choose each endpoint from the footage instead of forcing every shot to the same length. Do not assume a fixed shot count or invent hole numbers.
- Preserve the original composition, playback speed, colors and location audio. Do not add filters, grading, music, titles, progress bars or loudness normalization by default.
- By default, deliver a clean version and a matching trail version; deliver only one if requested. Style C uses a white trail with a subtle dark edge and about **0.45 seconds of fading history**.
- Review the entire visible flight frame by frame. Keep the trail head on the visible ball center. Only estimate after the ball becomes occluded, leaves the frame or cannot be identified reliably, and only with the user's permission. Resume observed tracking when it reappears. Otherwise, end and fade the trail at the last reliable position.
- Record `observed`, `manual_observed` or `predicted` for each tracking point. Whether estimated sections receive an on-screen label follows the user's preference; never describe predicted coordinates as measured flight or a verified landing point.

### Workflow and tool selection

1. **Inspect the sources.** Use `ffprobe` to check capture time, duration, frame rate, dimensions, rotation, color metadata and audio. Resolve ambiguities that affect ordering or shot count. Read [editing and tracking checks](references/editing-and-tracking.md) when selecting clips and verifying ball positions.
2. **Find the real strike.** Use contact sheets to locate candidates, then inspect frames around impact. The ball leaving the tee is the main evidence; impact sound, debris and club motion are supporting evidence. Save the takeaway, impact and full-finish evidence with each clip's edit points.
3. **Build the clean master first.** Handle mixed orientation, frame rates or color spaces with a suitable workflow. Never relabel SDR as HDR. For supported macOS HLG footage, follow the input schemas and commands in [rendering instructions](references/rendering.md).
4. **Verify the trail.** Treat detector output as candidate coordinates. Check ball centers, bright highlights, the tree line, hats, club occlusions and recovery after loss. Render from the verified tracking record, not a guessed full-flight curve.
5. **Render and preserve the audio.** Validate one or two shots before processing the full batch. Concatenate precisely trimmed PCM from the sources, encode the combined audio once, then mux it; encoding every segment to AAC separately can accumulate delays.
6. **Check and deliver.** Review practice-swing removal, setup timing, full finishes, color, trail placement and impact sound. Run technical checks for full-file decoding, frame counts, duration, timestamps, color metadata and audio alignment. Provide playable output paths, actual durations and version labels. Publishing or uploading requires a separate user request.

The bundled toolchain has these roles:

| Tool | Purpose and limits |
| --- | --- |
| `scripts/native_cut.swift` | Native macOS HEVC picture cuts for compatible clips with matching frame rate, geometry and color space; audio is handled separately. |
| `scripts/render_c.swift` | Composites style C onto upright BT.2020 HLG footage at a constant integer frame rate, producing 10-bit HEVC. It renders supplied coordinates; it does not detect the ball. |
| `scripts/finish_audio.py` | Trims and joins source PCM, encodes the combined audio once and muxes the result. |
| `scripts/verify_export.py` | Checks decoding, frames, color metadata, cut-boundary image differences and per-shot audio alignment. It does not replace visual or listening review. |

The Swift pipeline requires **macOS and Xcode Command Line Tools**. Audio and verification require **Python 3, FFmpeg/ffprobe, NumPy and SciPy**. SDR, PQ, variable frame rates, fractional rates such as 29.97 fps, or footage that has not been made upright need a suitable alternative workflow; do not force them through the HLG renderer by changing metadata.

The scripts do not upload media or collect account credentials. The host agent may process files according to its own configuration. See the [English user guide](README.md#english) for example requests, privacy boundaries and the actual validation scope.

If the user separately asks for TikTok or Douyin styling or retention optimization, research accessible current examples and distinguish verified popular posts from general style references. No edit can guarantee virality or a two-second exit rate below 30%.
