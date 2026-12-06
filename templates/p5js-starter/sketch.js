const PARTICLE_COUNT = 110;
const LOOP_SECONDS = 8;
let renderTime = 0;

function setup() {
  const canvas = createCanvas(1280, 720);
  canvas.parent("stage");
  pixelDensity(1);
  colorMode(HSB, 360, 100, 100, 1);
  noLoop();
}

function draw() {
  background(225, 58, 8);
  const phase = TWO_PI * ((renderTime % LOOP_SECONDS + LOOP_SECONDS) % LOOP_SECONDS) / LOOP_SECONDS;
  const centerX = width * 0.5;
  const centerY = height * 0.5;

  noStroke();
  for (let i = 0; i < PARTICLE_COUNT; i += 1) {
    const progress = (i + 0.5) / PARTICLE_COUNT;
    const seedAngle = i * 2.399963229728653;
    const radius = 34 + progress * 305;
    const angle = seedAngle + phase + 0.12 * sin(phase * 2 + seedAngle);
    const x = centerX + cos(angle) * radius;
    const y = centerY + sin(seedAngle * 1.73 + phase) * radius * 0.56;
    const hue = 38 + progress * 15;

    fill(hue, 76, 100, 0.78);
    circle(x, y, 1.6 + progress * 3.8);
  }

  noFill();
  stroke(42, 54, 78, 0.28);
  strokeWeight(1);
  circle(centerX, centerY, 176 + 8 * sin(phase));
}

window.__setRenderTime = function (seconds) {
  const value = Number(seconds);
  renderTime = Number.isFinite(value) ? value : 0;
  redraw();
};

window.__getRenderInfo = function () {
  return { width: 1280, height: 720, loopSeconds: LOOP_SECONDS, fps: 30 };
};
