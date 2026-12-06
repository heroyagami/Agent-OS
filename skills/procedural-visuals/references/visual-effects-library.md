# 程序化特效参数库

本文件定义可复用效果的参数词汇，不要求每个项目都实现全部效果。先按镜头意图选效果，再调参数；不要为了炫技堆叠无意义运动。

## 效果族与常用参数

| 效果 | 常用参数 | 适合场景 |
| --- | --- | --- |
| 粒子系统 | count、seed、speed、size、life、spread、attraction、palette | 背景氛围、聚合/消散、命中反馈 |
| 流场 | gridSize、fieldScale、force、step、trail、fade、seed | 烟雾、水墨、能量流动、风场 |
| 光效与拖尾 | glow、blur、decay、blendMode、trailLength | 箭矢轨迹、光线、强调重点 |
| 动态文字 | text、font、stagger、duration、easing、mask、safeArea | 标题、关键词、章节转场 |
| 音频响应 | fftBins、smoothing、threshold、attack、release、fallback | 口播/音乐节奏可视化 |
| 生成式背景 | palette、noiseScale、contrast、density、loopSeconds、seed | 法律口播背景、游戏大厅背景 |

## 统一效果简报

每个可复用效果至少记录：

~~~yaml
id: particles-orbit-v1
type: particles
canvas: { width: 1280, height: 720 }
fps: 30
durationSeconds: 8
loop: true
alpha: false
seed: 20261206
parameters:
  count: 110
  speed: 1
  palette: ["midnight", "warm-gold"]
render:
  mode: deterministic-frames
  output: png-sequence
~~~

字段可按项目扩展；尺寸、帧率、时长、循环、透明通道、种子和参数必须可追溯。

## 项目映射

- 法律自媒体：低干扰动态背景、证据链/法律关系图、关键词动效；保证文字可读，背景不抢信息。
- 麻将游戏：胡牌/结算粒子、祥云流动、牌面强调；最终效果需在实际游戏引擎内验证。
- 射箭游戏：箭矢拖尾、命中火花、风场/环境粒子；需在 Unity 目标设备和实际渲染管线内验证。
- 视频工作流：用固定帧时间生成图像序列，再交给 Remotion/FFmpeg；不要把 p5.js 当作时间轴/剪辑器替代品。
