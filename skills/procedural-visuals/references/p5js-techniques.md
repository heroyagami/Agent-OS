# p5.js 技术与渲染约定

## 基本模型

- p5.js 以 sketch 为单位；global mode 常见入口为 setup() 与 draw()。复杂项目可使用 instance mode，避免全局变量冲突。
- 2D 绘制优先使用 Canvas；只有需要 3D/WebGL 能力时才启用 WEBGL。
- p5.sound 是可选扩展，不应为了普通粒子或动态背景引入音频依赖。
- 先读取项目现有 package.json、锁文件和版本；不要在已有项目中无理由升级主版本。

## 确定性动画

视频渲染必须能由帧号或时间独立决定画面：

1. 定义 fps、duration 与 loopSeconds。
2. 使用 t = frameIndex / fps 或外部传入的秒数计算动画状态。
3. 随机元素使用固定 seed；相同 seed、时间和参数必须产生相同画面。
4. 对单帧渲染使用 noLoop()/redraw() 或项目等价机制；提供 setRenderTime(t) 之类的外部控制入口。
5. 避免以实时 millis()、不受控 requestAnimationFrame 累积状态或未固定随机数作为唯一时间来源。
6. 循环动画在 t=0 与 t=duration 处必须连续，必要时比较首尾帧。

起步模板固定使用 p5.js 1.11.3，并暴露 window.__setRenderTime(seconds)。这是可复现的兼容基线，不代表最新版本；升级前先核对迁移说明、API 和宿主浏览器。

## 性能与画质

- 用显式参数控制粒子数量、更新步长、噪声采样密度、拖尾衰减和像素密度。
- 在目标分辨率下实测；高分辨率或高粒子数先做小样，避免每帧创建大量对象。
- 可复用静态背景/离屏缓存；对移动端限制像素密度和粒子上限。
- 使用加色、模糊、阴影或透明叠加时检查带宽、边缘发灰、黑底污染和透明通道。
- 颜色空间、字体、纹理和混合模式应显式设置，避免依赖浏览器默认值。

## 导出边界

p5.js 负责绘制，不默认负责最终 MP4 编码。优先逐帧输出 PNG/WebP 序列或可验证的中间素材，再由现有 Remotion/FFmpeg 工具链合成；若宿主没有浏览器自动化或逐帧截图能力，先报告限制，不虚构导出结果。

## 官方资料

- [p5.js Reference](https://p5js.org/reference/)
- [p5.js Learn](https://p5js.org/learn/)
- [p5.js GitHub Releases](https://github.com/processing/p5.js/releases)
- [p5.sound GitHub](https://github.com/processing/p5.sound.js)
- [Three.js Documentation](https://threejs.org/docs/)
