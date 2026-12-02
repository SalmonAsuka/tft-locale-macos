# TFT Locale for macOS — 云顶之弈简体中文助手

[English README](README.md)

针对 macOS 独立云顶之弈客户端的非官方国服简体中文（zh_CN）工具。

## 创作灵感与原理

这个项目源于我在 MacBook 上玩欧服云顶之弈时发现的一个细节：直接打开 macOS 上的独立云顶之弈应用，并不会马上进入游戏，而是先自动打开 Riot 客户端，再由玩家手动点击「游玩」。

我发现，如果在打开应用前修改语言为国服简体中文（zh_CN），Riot 客户端启动时就可能将其重置成区域默认语言（en_US）。但如果等 Riot 客户端打开之后、点击「游玩」之前再修改语言，欧服独立云顶就可以成功以国服中文启动。

因此，我编写了这个工具，自动检测 Riot 客户端启动，并在云顶游戏尚未启动时恢复 zh_CN，以避开启动阶段的语言重置。工具不会在游戏运行期间持续修改配置，也不能保证阻止所有未来的重置。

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
