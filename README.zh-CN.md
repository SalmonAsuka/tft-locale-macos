# TFT Locale for macOS — 云顶之弈简体中文助手

[English README](README.md)

针对 macOS 独立云顶之弈客户端的非官方国服简体中文（zh_CN）工具。

## 创作灵感与原理

这个项目源于我在 MacBook 上玩欧服云顶之弈时发现的一个细节：直接打开 macOS 上的独立云顶之弈应用，并不会马上进入游戏，而是先自动打开 Riot 客户端，再由玩家手动点击「游玩」。

我发现，如果在打开应用前修改语言为国服简体中文（zh_CN），Riot 客户端启动时就可能将其重置成区域默认语言（en_US）。但如果等 Riot 客户端打开之后、点击「游玩」之前再修改语言，欧服独立云顶就可以成功以国服中文启动。

因此，我编写了这个工具，自动检测 Riot 客户端启动，并在云顶游戏尚未启动时恢复 zh_CN，以避开启动阶段的语言重置。工具不会在游戏运行期间持续修改配置，也不能保证阻止所有未来的重置。

## 下载 macOS App（推荐）

**[前往 GitHub Releases 下载](https://github.com/SalmonAsuka/tft-locale-macos/releases)**

支持 Apple Silicon（M 系列芯片）、macOS 13 或更高版本。图形版无需安装 Python、riot-locale、Homebrew 或 Xcode。

### 首次使用

1. 在 Releases 中下载最新版的 macOS arm64 ZIP 文件。
2. 解压后，将 `TFT Locale.app` 拖到「应用程序」文件夹。
3. 尝试打开 TFT Locale。如果 macOS 提示无法验证开发者，先确认文件来自本项目的 GitHub Releases 且未被篡改，再前往「系统设置 → 隐私与安全性 → 安全性」，找到 TFT Locale 并点击「仍要打开」，按照系统提示完成确认。不要关闭系统整体安全保护。[Apple 官方说明](https://support.apple.com/zh-cn/102445)。
4. 打开 TFT Locale，点击「启用」以安装当前用户的后台汉化助手。不需要管理员权限。
5. 如果曾安装本项目旧版 TFT 专用助手，应用会显示「迁移旧版」。按提示确认即可。请另行卸载 riot-locale 以避免冲突。
6. 点击「启动云顶之弈」，或直接从 macOS 打开独立云顶应用。

### 游戏安装位置

从 v0.2.2 起，App 会优先读取 Riot 产品配置中的实际安装位置，再通过 macOS 应用注册信息和默认目录查找独立云顶。支持不同安装目录（包括已挂载外接磁盘），前提是 Riot 或 macOS 正确识别游戏。若自动检测失败，从 v0.2.3 起可以在 App 中点击「游戏位置…」，手动粘贴完整的 .app 路径（例如 `/Applications/Teamfight Tactics.app` 或 `/Volumes/Games/Teamfight Tactics.app`），或点击「浏览…」选择游戏。访达中找到游戏后按住 Option 并右键即可选择「拷贝为路径名称」。保存时会验证是否为独立版云顶；也可以点击「恢复自动检测」。此选项仅保存到本工具，不会更改 Riot 的安装目录。

### 实时汉化提示

- **客户端已打开，请等待语言更改。**：后台正在等待或恢复语言设置，请不要立即点击游玩。
- **客户端已打开，语言已更改完成，请点击游玩开始游戏。**：检测到正式服本地配置已稳定为 zh_CN，即可在 Riot 客户端点击「游玩」。
- 首次切换如果出现更新，可能是在下载官方中文语言包；更新完成后以实际游戏语言为准。

退出 App 不会关闭后台助手。如需停止，请在 App 内点击「停用」。新版本仅进行了本地编译与配置转换自检，未来游戏更新可能影响功能。

当前 App 使用临时签名，尚未经过 Apple 官方公证。macOS 可能会提示无法验证开发者。

## 脚本版（可选）

以下说明适用于原始 Python 脚本版本；图形 App 用户无需执行。

## 使用要求

- macOS，已安装独立版 TFT。
- Python 3.9 或更新版本。
- 原始方案于 2026 年 12 月在 Apple Silicon Mac 欧服实测成功。整理后的开源版尚未完成实机安装及对局测试，其他服务器未验证。

## 安装

解压或克隆项目，在项目目录打开终端，执行：

```bash
bash install.sh
```

### 日常使用

1. 在 macOS 上正常打开独立版 **Teamfight Tactics（云顶之弈）** 应用。
2. Riot 客户端会自动打开，等待几秒（建议约 10 秒），让后台程序完成语言切换。
3. 点击「游玩」。
4. 如果首次切换时出现更新提示，通常是可能正在下载中文语言包的迹象，请等待更新完成。
5. 进入游戏，确认是否显示国服简体中文。更新提示不是成功的绝对保证，之后已经下载语言包时也可能不再出现更新。

以后正常启动游戏即可，无需每次手动打开终端。

无需 sudo，无需安装第三方 Python 库。安装前请停止其他会修改同一 TFT 配置文件的助手，避免冲突。

## 检查状态

```bash
python3 "$HOME/Library/Application Support/TFTLocaleMacOS/tft_locale.py" status
```

状态包含当前配置语言、区域、已下载语言包及最近一次游戏启动语言。

## 卸载与恢复

```bash
bash uninstall.sh
```

退出 Riot 及所有游戏后，可恢复最近一次备份中的语言设置：

```bash
python3 "$HOME/Library/Application Support/TFTLocaleMacOS/tft_locale.py" restore
```

备份及日志保存在 `~/Library/Application Support/TFTLocaleMacOS/`，卸载时保留。

## 注意事项

- 仅修改独立云顶正式服本地产品配置中的语言字段，不改服务器、英雄联盟、PBE 或游戏程序。
- 后台每 3 秒检查一次，检测到游戏运行则跳过；每次 Riot 启动最多修改六次。
- 不提供、替换或分发游戏语言包，语言资源由 Riot 客户端下载。
- 本项目非 Riot 官方产品。游戏更新后可能失效，请自行判断是否使用。

感谢 [riot-locale](https://github.com/LindseyZ1205/riot-locale) 与 [LOLauncher](https://github.com/ChenglongMa/LOLauncher) 等社区项目提供思路。本工具独立实现，不依赖上述项目。

MIT 许可证。


## 免责声明

本项目为免费、开源、非商业性的第三方社区工具，与 Riot Games 或腾讯游戏无官方关联，也未经其认可或赞助。只调整本地语言配置，不提供作弊功能，不修改游戏程序、反作弊或服务器设置，不分发游戏资源。相关游戏名称和商标归各自权利人所有。软件按现状提供，不能保证与所有版本兼容；使用者应了解服务条款及相关风险。权利人如有异议，可以通过 GitHub 联系开发者。
