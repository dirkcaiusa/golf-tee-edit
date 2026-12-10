# 移动端与豆包可用性 / Mobile compatibility

核查日期：2026-12-10。区分技能安装、指令调用和视频实际执行，不能以“能读 SKILL.md”代替剪辑成功。

| 使用方式 | 当前结论 |
| --- | --- |
| 豆包 iOS/Android，直接在手机本地运行本包 | 不支持附带执行链：Swift 工具依赖 macOS AVFoundation/VideoToolbox 与 Xcode Command Line Tools，还需要 FFmpeg/Python/NumPy/SciPy。安装指令不能补足这些能力。 |
| 手机作为入口，调用已连接的 Mac | 条件可行的路径，但本 skill 尚未完成豆包手机端到端验证；须实际确认账号有电脑运行环境、Mac 在线、能执行脚本并访问授权原片和工作目录。 |
| 手机调用云电脑/云端沙箱 | 先检查执行系统。普通 Linux/Windows 环境不能运行本包原生 HLG 渲染器；不能仅因能运行 Python 就声称完整可用。 |
| 已上架的 Skill/MCP 服务 | 平台入口不等于本包已上架。本包没有远程视频处理服务；若改为云渲染，需另行实现视频传输、作业与结果交付，不是修改一行平台配置即可完成。 |

本仓库的标准豆包插件清单 `packaging/doubao/plugin.json` 当前为 `pluginVisiblePlatforms: ["pc"]`。这是插件入口的平台可见性限制；独立 `doubao-skill` ZIP 是另一种入口，不含该插件字段，但同样没有因此获得手机运行 Swift 的能力。没有完成移动验证前，保留 PC 声明，不承诺手机安装后即可剪辑。

## 证据与限制

1. [豆包官方技能接入指南](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide)：Skill 可结合脚本和工具；独立技能包的 SKILL.md 位于 ZIP 根目录。公开上架需资质与审核，和个人指定/导入技能不是同一件事。
2. [飞书官方：豆包工作的入口与技能](https://www.feishu.cn/content/article/7677519271848610746)：支持从手机发起/接续任务；独立客户端是 PC，移动场景由豆包/飞书承接，能力受当前客户端与开放范围影响。官方说明支持对话式安装、导入技能和手动选择技能，但未证明这个包在具体手机账号可直接安装并成功执行。
3. [飞书官方帮助：飞书 AI](https://www.feishu.cn/hc/zh-CN/articles/257240089464-%E5%BF%AB%E9%80%9F%E4%BA%86%E8%A7%A3%E9%A3%9E%E4%B9%A6-ai)：列有手机遥控电脑能力。它支持手机作为控制入口的判断，不证明手机原生运行本渲染器。
4. [盈米官方接入实测](https://www.yingmi.cn/archives/949.html)：介绍豆包手机客户端的技能入口、工作任务 Turbo 和对话运行环境，可指挥本地/云电脑。这是已接入服务商的实例，并非本视频 skill 的验收结果。

未完成：指定手机型号/系统/App版本的安装、技能可见性、Mac连接、手机原片传输、逐帧读取、完整渲染与回传播放。以上均不能标“已验证”。

## 从手机发起时的执行规则

1. 先辨明任务实际运行在手机、云环境还是已连接的 Mac；检查媒体读取、帧查看、本地命令与保存结果的能力。
2. 已连接 Mac 才走本包原生 HLG 链路；原片需在获授权的 Mac 目录中，手机附件可见不等于脚本已有本地路径。上传/同步素材须在用户授权范围内。
3. 默认 A，允许用户指定 B/D；直接硬切多洞，不插入下一洞过场。
4. 若没有可用执行环境，明确给出缺项与可行路径，保留剪辑清单/模板选择；不能伪造已导出的成片，也不能用生成式视频替代真实击球。
5. 验证时记录设备/App版本、执行环境、可见技能版本、输入/输出、帧数/颜色/原声检查，以及手机端实际可播放结果。

## English

The phone can be a task/control surface, but this package is not a native iOS/Android renderer. Its bundled export chain needs macOS, Apple media frameworks and command-line tools. A connected, authorized Mac is a conditional route; this skill has not been end-to-end tested through Doubao mobile. Ordinary Linux/Windows cloud runtimes cannot run the native HLG chain. The standard Doubao plugin remains PC-visible; standalone skill import does not remove runtime dependencies. Check the actual execution host and media access, report missing capabilities, and never claim mobile success from installation alone.
