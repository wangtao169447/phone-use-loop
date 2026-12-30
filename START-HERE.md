# Phone Use Loop · Developer Preview RC8

Private test build · 本地测试候选。临时签名，未公证。仅在确认文件来源且系统允许时运行。Apple Silicon，编译目标 macOS 12+，旧系统兼容性待实测。需要 Android Platform-Tools 和一台授权调试的 Android 测试机。无需 Python、Node、APK、账号或模型密钥。

## 复制给能用本机终端的编程助手
> 请先读取本文件。检查 macOS 版本、Apple Silicon、发行包 SHA-256 和 loop 单程序的签名完整性。缺 ADB 请先征得我同意，再从 Android 官方安装 Platform-Tools。不要修改安全策略、移除隔离属性、上传界面或索取密钥。让我自己确认 USB 调试。进入解压出的 Loop，执行 ./loop check。系统拦截或设备异常就停止。检查通过后先问我能否开始，得到确认后运行一次 ./loop observe，仅观察蓝球，未获单独同意不点击。报告六组观测和拒绝原因。任何失败都不要自动重试。

## 自己运行
从 https://developer.android.com/tools/releases/platform-tools 获取 Mac 平台工具。将 platform-tools 文件夹放在 ~/Library/Android/sdk/ 下，或把它加入 PATH。只连接一台空闲 Android 测试机。启用 USB 调试，确认电脑可信后授权。完成默认浏览器首次设置，使用默认缩放，竖屏解锁，全屏运行，勿切换应用。
在解压出的 Loop 目录打开终端。

    ./loop check
    ./loop observe

observe 打开本机受控页面，只采样不点击。check 只检查 ADB 连接，不读屏。all 打开本机实验页并操作手机。浏览器留下历史和标签页。顺序如下，亦可单项运行。

- ./loop motion  连续观察蓝球，预测位置，点击一次后检查两帧。
- ./loop level  向左试探，画面更歪时保持按压反向调平。
- ./loop direct  同向对照，画面改善时继续向左。
- ./loop rank  读榜首、查分、返回核对前三名。

出现 STOP 请先查看手机。经历异常中断，可用 adb reverse --list 检查本次转发，勿清理其他任务端口。系统安全拦截时请停止，不要关闭系统保护。使用完毕可撤销本机调试授权。
本包通过本机回环服务和 USB 转发提供受控页面，连续截图在 Mac 内存处理。使用专门设计的颜色和字形。没有游戏策略、实时视频流、自然语言规划、在线学习或完整工作台。
