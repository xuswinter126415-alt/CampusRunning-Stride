# CampusRunning 步幅范围版

基于 [EmberCollective/CampusRunning v3.1.2](https://github.com/EmberCollective/CampusRunning/tree/v3.1.2) 修改，用于生成模拟跑步轨迹和测试 FIT 数据。请遵守运动平台和所在学校的规定。

## Windows 便携版

从 [Releases](https://github.com/xuswinter126415-alt/CampusRunning-Stride/releases) 下载 Windows x64 压缩包，完整解压后双击 `CampusRunningGen.exe`，保留同目录的 `_internal` 文件夹。软件包未签名。

## 自定义步幅

在参数区填写最小和最大步幅（厘米），例如 90 和 100，启用轨迹并选择 FIT。程序按各轨迹点的速度调整步频，使导出的单步距离落在范围内。两项都留空时使用原算法。若整数步频无法满足指定区间，请放宽范围或调整配速。

## 从源码运行

在 Python 3.12 或 3.13 虚拟环境中运行以下命令，然后打开 http://127.0.0.1:5000 。

```shell
python -m pip install -r requirements.txt
python -m flask --app app:create_app run
```

命令行示例

```shell
python main.py single --date 2026-11-07 --distance 2 --pace 6 --stride-range-cm 90 100
```

测试与桌面版打包

```shell
python -m pytest tests/test_stride_range.py
python -m pip install -r requirements-desktop.txt
python -m PyInstaller campus_running.spec
```

本仓库包含默认操场轨迹和 easy_run 模板。原项目使用 [MIT 许可](LICENSE)，地图组件见 [Leaflet 许可](web/static/vendor/leaflet/LICENSE)。
