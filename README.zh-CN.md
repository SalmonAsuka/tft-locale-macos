# TFT Locale for macOS — 云顶之弈简体中文助手

[English README](README.md)

针对 macOS 独立云顶之弈客户端的非官方国服简体中文（zh_CN）工具。

## 原理

Riot 客户端打开时可能把 zh_CN 重置为 en_US。本工具在 Riot 已启动、独立云顶尚未启动的时间段修改正式服本地语言配置，自动备份并限制重复写入。

## 使用要求

- macOS，已安装独立版 TFT。
- Python 3.9 或更新版本。
- 原始方案于 2026 年 12 月在 Apple Silicon Mac 欧服实测成功。整理后的开源版尚未完成实机安装及对局测试，其他服务器未验证。

## 安装

解压或克隆项目，在项目目录打开终端，执行：

```bash
bash install.sh
```

正常打开 Riot 客户端，等待约 10 秒，再点击开始。首次可能需要下载官方语言资源。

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
