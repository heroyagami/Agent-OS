# p5.js 起步模板

## 用途

这是 Agent-OS 的轻量 2D 程序化视觉起步模板，附带一段原创、确定性粒子轨道示例。它不是 OpenProcessing 作品的复制品，也不是完整的视频导出器。

## 运行

1. 在本目录启动本地静态 HTTP 服务（例如 Python 标准库的 http.server），再用浏览器打开；不要直接双击 file:// 页面。
2. index.html 固定引用 p5.js 1.11.3，版本来自 [官方 v1.11.3 Release](https://github.com/processing/p5.js/releases/tag/v1.11.3)。升级版本前先核对 API、许可和回归效果。
3. 离线或生产部署时，将经过核验的 p5.min.js 放入本地 vendor 目录并更新 script 引用；同时保留上游许可证/NOTICE。不要把 CDN 可访问当成生产可用性保证。
4. 修改 sketch.js 中的粒子数量、调色板、运动公式与循环时长；保持时间输入可确定。

## 逐帧渲染契约

- 画布：1280×720；循环周期：8 秒；动画状态由传入秒数计算。
- 页面提供 window.__setRenderTime(seconds)，调用后以 noLoop()/redraw() 重绘指定时刻。
- 浏览器自动化/宿主可在每帧调用 setRenderTime(frameIndex / fps)，截取 PNG 序列，再交给 Remotion/FFmpeg 合成。
- 当前模板只提供绘制代码和时间控制接口；没有在此仓库内实现浏览器截图、编码或 MP4 导出。实际导出必须由宿主执行并回看。

## 许可证

p5.js 依赖本身遵循其 LGPL-2.1 许可证；使用或分发时遵守上游条款。示例 sketch.js 为 Agent-OS 新写的原创代码，不包含第三方作品片段。
