# Golf Tee Edit · 高尔夫开球剪辑

作者 **dirkcaiusa** · **0.1 初版（0.1.0）** · [MIT](LICENSE)

[English guide](#english) · [中文说明](#能做什么)

把高尔夫开球原片整理成原色原声的集锦：按拍摄时间排序、去掉空挥、保留正式起杆前约一秒到完整收杆，并可合成白色渐隐短尾轨迹。

**这是给 Agent 使用的工作流程与本地工具包，不是开箱即用的自动球追踪模型。** 实际击球识别和轨迹坐标需要视觉审查。首次使用建议从 1–2 杆样片开始。

## 能做什么

- 核对拍摄时间、重复片段、真正击球和完整收杆，适应不同杆数及文件命名。
- 输出无轨迹版和 C 版白色短尾，默认保留原构图、原速、原色和现场声音。
- 球可见时紧跟实测球位；用户允许时，丢失后根据既有运动估计，并在工作记录中区分实测和估计。
- 合并原始音频后一次编码，检查帧数、时序、色彩标签、切点背景与逐杆声音同步。

## 使用条件

Agent 需要能够读取本地视频、查看视频帧、执行命令并保存文件。附带 Swift 工具使用 macOS 的 AVFoundation、CoreGraphics 和 VideoToolbox，需要可用的 Xcode Command Line Tools。音频和验收工具需要 Python 3、FFmpeg/ffprobe，验收另需 NumPy、SciPy。

`render_c.swift` 只支持 **BT.2020 HLG、摆正后的画面、恒定整数帧率**，输出 10-bit HEVC。SDR、PQ、变帧率、29.97 等非整数帧率和混合方向素材需要其他适合其色彩与时序的流程。Windows/Linux 可参考剪辑和跟踪规范，**不能直接运行附带的 Swift 渲染链路**。

本地脚本不调用云端服务、不要求 API Key、不自带上传或发布功能。Agent 如何处理输入文件仍取决于所用宿主及其配置。

## 安装与调用

也可通过通用 `skills` CLI 安装（需要 Node.js 22.20 或更新版本）：

```bash
npx skills add dirkcaiusa/golf-tee-edit --skill golf-tee-edit
```

命令会让你选择安装到哪个 Agent。仅查看仓库中的技能可用 `npx skills add dirkcaiusa/golf-tee-edit --list`。CLI 能发现并安装此仓库，不代表 skills.sh 排行榜已经收录；榜单按实际安装数据更新。

下载 [Releases](https://github.com/dirkcaiusa/golf-tee-edit/releases) 的标准技能包，解压出 `golf-tee-edit` 文件夹，放入所用 Agent 的 skills 目录。例如：

- Codex：`~/.codex/skills/golf-tee-edit/`
- WorkBuddy 本地技能：`~/.workbuddy/skills/golf-tee-edit/`
- 其他支持 Agent Skills 的工具：使用对应的技能导入入口。

安装后让宿主重新发现技能，并提供原片的实际路径：

> 使用 golf-tee-edit 剪辑这些高尔夫开球视频。按拍摄时间排序，去掉空挥，保留正式起杆前约一秒到完整收杆。输出原色原声的无轨迹版和白色短尾轨迹版；球看不见时先结束轨迹。

如果希望延长不可见部分，可另行说明：

> 球看不清后允许按此前运动短时估计，重新看见球后恢复实测跟踪，并保留逐帧状态记录。

具体步骤见 [SKILL.md](SKILL.md)，坐标与剪辑点约定、编译和运行命令见 [渲染说明](references/rendering.md)。脚本不会自动生成剪辑点或跟踪点；输入 JSON 必须先根据实际素材核实。

## 0.1 的范围

- 无自动检测模型、无人值守全流程或“一键爆款”承诺。
- 没有测距或落点判定能力；推测轨迹不能证明球实际落在哪里。
- 默认不加入滤镜、音乐、标题包装和进度条，用户可另行指定。
- 技术验收不能替代对空挥、球位、遮挡和完整收杆的视觉核对。
- 只发布技能说明、源代码与打包资源，不附带个人原片、账号数据或机器相关可执行文件。

## 市场发布包

不同市场对清单字段和目录结构要求不同；发布产物由 `packaging/build_release.py` 生成，标准技能正文和渲染脚本共用同一来源。

构建需要 Python 3 和 PyYAML；在仓库根目录运行 `python3 packaging/build_release.py`，输出位于 `dist/`。发布包分别标为 `standard`、`workbuddy`、`skillhub`、`doubao` 和 `doubao-skill`，并附 SHA-256 校验文件。

豆包「公开技能 → 创建技能」使用 `doubao-skill` 包，`SKILL.md` 直接位于 ZIP 根目录。`doubao` 包则用于标准插件入口，内含插件清单和业务 Skill，限定桌面端可见；没有附加远程服务。两个入口的包结构不同，按实际上传页面选择。

实际检查结果和待验证项见 [评测记录](EVALUATION.md)，本地文件处理方式见 [隐私说明](PRIVACY.md)。

GitHub Release 可下载不代表腾讯或豆包市场已审核上架；市场状态以各平台的实际回执为准。

## English

**Golf Tee Edit 0.1 · package version 0.1.0 · by dirkcaiusa · [MIT license](LICENSE)**

Turn long golf tee-shot recordings into an edit that keeps the real swings, their full finishes and the original on-course sound. Export a clean version and, if wanted, a matching version with a short, fading white ball trail.

This is an **agent workflow and local toolset**, not an unattended video editor or an automatic ball-tracking model. An agent with vision capabilities or a human must review the footage and supply verified edit points and tracking coordinates. Start with one or two shots to check that the tools fit your material.

### What the edit includes

- Capture-time ordering, checks for duplicate shots and removal of practice swings and waiting.
- About **one second before the real takeaway through the full finish**, adjusted to each shot.
- Original framing, playback speed, colors and location audio. Filters, music, titles and progress graphics are optional requests, not defaults.
- An optional **style C white trail** with a subtle dark edge and approximately **0.45 seconds of fading history**. Its head follows the visible ball center.
- Short-term estimation after tracking is lost **only when you permit it**. The working record distinguishes observed and predicted positions; tracking returns to observed positions when the ball reappears. Without permission, the trail ends and fades at the last reliable position.
- Technical export checks and a visual/listening review of shot selection, full finishes, colors, ball positions and impact sound.

There is no fixed shot count or assumed course layout. Predicted flight is not a distance measurement or proof of where the ball landed. The skill does not promise viral reach, a particular completion rate or a two-second exit-rate target.

### Install and start

From AgentSkill, use the install command shown on the listing:

```text
/learn @dirkcaiusa/golf-tee-edit
```

Alternatively, use the `skills` CLI with Node.js 22.20 or newer and select your target agent:

```bash
npx skills add dirkcaiusa/golf-tee-edit --skill golf-tee-edit
```

You can also download the standard package from [GitHub Releases](https://github.com/dirkcaiusa/golf-tee-edit/releases), extract the `golf-tee-edit` folder into your host's skills directory, then reload its skill discovery. For example, Codex can use `~/.codex/skills/golf-tee-edit/`. Installation alone does not establish that a host can read videos, inspect frames or execute the local tools.

Provide the actual paths to your footage and an output directory. For example:

> Use golf-tee-edit on the videos in `/path/to/tee-shot-footage`. Sort them by capture time, remove practice swings, and keep roughly one second before the real takeaway through each full finish. Preserve the original colors and sound. Export clean and fading-white-trail versions to `/path/to/output`. Stop the trail when the ball is no longer visible; do not estimate unseen flight.

To allow a short extension, add:

> After the ball becomes untrackable, you may estimate briefly from its prior motion. Resume observed tracking if it reappears. Keep observed and predicted points separate in the working record. Do not infer a landing point or shot distance.

### Example requests and expected behavior

These are evaluation scenarios, not a claim that every scenario has passed in every host.

| Request | Expected behavior |
| --- | --- |
| “Sort these tee shots by capture time and check for duplicates.” | Read embedded media timestamps, verify the scenes and count the actual shots. Do not rely on filenames alone. |
| “Remove the practice swings and keep the complete finishes.” | Confirm the ball leaves the tee; retain about one second of preparation before takeaway and each full finish. |
| “Export clean and white-trail versions.” | Use matching edit points and preserve source color and sound in both versions. |
| “Stop the trail when you cannot see the ball.” | End at the last reliable position and fade; do not invent the rest of the flight. |
| “You may estimate briefly after the ball disappears.” | Estimate only after loss, record predicted points and resume observed tracking when possible. |
| “Check whether these SDR clips work with the bundled renderer.” | Explain the HLG-only rendering constraint and choose a suitable alternative; never relabel SDR as HDR. |
| “Check the finished video's frames, colors and sound sync.” | Perform technical checks and identify the visual and listening checks that still require review. |
| “Edit my tee shots,” with no footage supplied. | Ask for the source paths; do not fabricate videos, tracking data or results. |

### Requirements and supported footage

| Component | Requirement |
| --- | --- |
| Agent host | Access to the chosen local files, video-frame inspection, command execution and permission to save outputs. |
| Swift cutting and rendering tools | macOS with Xcode Command Line Tools; they use AVFoundation, CoreGraphics and VideoToolbox. |
| Audio and export verification | Python 3, FFmpeg/ffprobe, NumPy and SciPy. |
| Bundled trail renderer | Upright **BT.2020 HLG** footage at a **constant integer frame rate**; outputs **10-bit HEVC**. |

SDR, PQ, variable frame rates, fractional rates such as 29.97 fps, mixed orientation or incompatible clip properties require an appropriate alternative workflow. Windows and Linux users can apply the editing and tracking instructions, but cannot directly run the bundled macOS Swift pipeline. The scripts do not automatically create edit-point or tracking JSON; those inputs must be checked against the footage first.

Read the [English skill instructions](SKILL.md#english) for the workflow. Detailed coordinate schemas and executable commands are in the [rendering reference](references/rendering.md) (Chinese).

### Validation and limitations

The recorded technical checks on **6 December 2026** included compiling both Swift tools and running a synthetic HLG sample through cutting, trail rendering, audio muxing and export verification. The 960×540, 60 fps test produced 50 frames of 10-bit HEVC; decoding, frame counts, presentation timestamps and HLG color metadata passed.

That sample was **silent**, so its audio result does not verify real impact-sound synchronization. Its manually specified trail tested rendering and timing, not automatic ball-detection accuracy. Full end-to-end tests inside WorkBuddy and Doubao were **not executed**. Real shot selection, ball tracking, occlusion recovery, perceived color and impact sound still need review with the actual host and footage. See the [evaluation record](EVALUATION.md) for the original evidence and remaining checks.

### Privacy and licensing

The bundled scripts read the selected local videos and JSON inputs and write local outputs and intermediate files. They contain no cloud upload, telemetry, account registration or API-key collection. This does not imply that the agent host is offline: its handling of files, screenshots, prompts and logs depends on its own configuration and policies.

Source files stay in their original location. Outputs and intermediate files remain in the chosen work directory until you remove them. You do not need to send private footage or credentials to the author. See the [privacy notice](PRIVACY.md); keep sensitive material out of public GitHub issues.

The skill is released under **MIT**, allowing reuse, modification and commercial use while retaining the copyright and license notice. Author: **dirkcaiusa**. A GitHub release or installation does not imply that every marketplace has approved the listing.
