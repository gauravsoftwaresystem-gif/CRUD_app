import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

function buildProductModel(style, colorHex) {
  const group = new THREE.Group();
  const baseColor = new THREE.Color(colorHex || "#1f2937");

  const bodyMat = new THREE.MeshStandardMaterial({
    color: baseColor,
    roughness: 0.35,
    metalness: 0.18,
  });

  const metalMat = new THREE.MeshStandardMaterial({
    color: 0xd1d5db,
    roughness: 0.25,
    metalness: 0.82,
  });

  const warmAccentMat = new THREE.MeshStandardMaterial({
    color: 0xfef3c7,
    emissive: 0xfde68a,
    emissiveIntensity: 0.35,
    roughness: 0.4,
  });

  if (style === "speaker") {
    // Sleek cylindrical studio speaker with brushed aluminum top & base
    const body = new THREE.Mesh(new THREE.CylinderGeometry(0.68, 0.72, 1.55, 48), bodyMat);
    body.position.y = 0.05;
    body.castShadow = true;

    const topCap = new THREE.Mesh(new THREE.CylinderGeometry(0.66, 0.68, 0.08, 48), metalMat);
    topCap.position.y = 0.86;
    topCap.castShadow = true;

    const baseFoot = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 0.1, 48), metalMat);
    baseFoot.position.y = -0.76;
    baseFoot.castShadow = true;

    group.add(body, topCap, baseFoot);
  } else if (style === "bottle") {
    // Matte insulated vessel / flask silhouette
    const flask = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.48, 1.55, 40), bodyMat);
    flask.position.y = -0.05;
    flask.castShadow = true;

    const shoulder = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.46, 0.22, 40), bodyMat);
    shoulder.position.y = 0.83;
    shoulder.castShadow = true;

    const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.26, 40), metalMat);
    cap.position.y = 1.07;
    cap.castShadow = true;

    group.add(flask, shoulder, cap);
  } else if (style === "lamp") {
    // Minimalist architectural desk lamp
    const base = new THREE.Mesh(new THREE.CylinderGeometry(0.65, 0.68, 0.1, 40), bodyMat);
    base.position.y = -0.75;
    base.castShadow = true;

    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.4, 24), metalMat);
    stem.position.set(-0.22, -0.05, 0);
    stem.rotation.z = -0.15;
    stem.castShadow = true;

    const shade = new THREE.Mesh(new THREE.ConeGeometry(0.55, 0.52, 36), bodyMat);
    shade.position.set(0.18, 0.72, 0);
    shade.rotation.z = 0.28;
    shade.castShadow = true;

    const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.18, 24, 20), warmAccentMat);
    bulb.position.set(0.24, 0.53, 0);

    group.add(base, stem, shade, bulb);
  } else if (style === "headphones") {
    // Minimal over-ear studio headphones silhouette
    const band = new THREE.Mesh(
      new THREE.TorusGeometry(0.75, 0.075, 20, 48, Math.PI),
      bodyMat
    );
    band.position.y = 0.18;
    band.castShadow = true;

    const leftCup = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.22, 32), bodyMat);
    leftCup.rotation.z = Math.PI / 2;
    leftCup.position.set(-0.74, -0.02, 0);
    leftCup.castShadow = true;

    const rightCup = leftCup.clone();
    rightCup.position.x = 0.74;

    const leftPad = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.07, 16, 32), metalMat);
    leftPad.rotation.y = Math.PI / 2;
    leftPad.position.set(-0.62, -0.02, 0);

    const rightPad = leftPad.clone();
    rightPad.position.x = 0.62;

    group.add(band, leftCup, rightCup, leftPad, rightPad);
  } else if (style === "keyboard") {
    // Compact 75% aluminum wireless mechanical keyboard
    const chassis = new THREE.Mesh(new THREE.BoxGeometry(1.75, 0.16, 0.82), metalMat);
    chassis.position.y = -0.22;
    chassis.rotation.x = 0.14;
    chassis.castShadow = true;

    const keyDeck = new THREE.Mesh(new THREE.BoxGeometry(1.62, 0.09, 0.7), bodyMat);
    keyDeck.position.set(0, -0.11, -0.01);
    keyDeck.rotation.x = 0.14;
    keyDeck.castShadow = true;

    group.add(chassis, keyDeck);
  } else {
    // Minimalist rounded/chamfered studio product box
    const box = new THREE.Mesh(new THREE.BoxGeometry(1.35, 1.05, 1.0), bodyMat);
    box.position.y = -0.15;
    box.castShadow = true;

    const band = new THREE.Mesh(new THREE.BoxGeometry(1.37, 0.14, 1.02), metalMat);
    band.position.y = 0.18;
    band.castShadow = true;

    group.add(box, band);
  }

  return group;
}

export function initStudioViewer(options) {
  const container = document.getElementById(options.containerId);
  if (!container) return null;

  let item = options.item || { model_style: "package", color_hex: "#1f2937" };
  if (options.dataScriptId) {
    const el = document.getElementById(options.dataScriptId);
    if (el) {
      try {
        const parsed = JSON.parse(el.textContent || "[]");
        if (Array.isArray(parsed) && parsed.length > 0) item = parsed[0];
      } catch {
        // fallback to default
      }
    }
  }

  const width = Math.max(container.clientWidth, 260);
  const height = Math.max(container.clientHeight, 260);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.setSize(width, height);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.08;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();

  const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 50);
  camera.position.set(2.6, 1.7, 3.4);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.07;
  controls.enablePan = false;
  controls.minDistance = 2.2;
  controls.maxDistance = 6.5;
  controls.maxPolarAngle = Math.PI * 0.52;
  controls.target.set(0, 0.05, 0);

  // Soft 3-point product photography lighting
  scene.add(new THREE.HemisphereLight(0xffffff, 0xe2e8f0, 1.25));

  const keyLight = new THREE.DirectionalLight(0xffffff, 1.9);
  keyLight.position.set(3.5, 5.5, 4.0);
  keyLight.castShadow = true;
  keyLight.shadow.mapSize.set(1024, 1024);
  keyLight.shadow.camera.near = 0.5;
  keyLight.shadow.camera.far = 16;
  keyLight.shadow.bias = -0.001;
  scene.add(keyLight);

  const fillLight = new THREE.DirectionalLight(0xf1f5f9, 0.85);
  fillLight.position.set(-4, 2.5, -2.5);
  scene.add(fillLight);

  // Clean shadow-receiving studio pedestal plane
  const shadowPlane = new THREE.Mesh(
    new THREE.CircleGeometry(3.2, 64),
    new THREE.ShadowMaterial({ opacity: 0.14 })
  );
  shadowPlane.rotation.x = -Math.PI / 2;
  shadowPlane.position.y = -0.84;
  shadowPlane.receiveShadow = true;
  scene.add(shadowPlane);

  const turntable = new THREE.Group();
  scene.add(turntable);

  function setModel(style, colorHex) {
    while (turntable.children.length > 0) {
      turntable.remove(turntable.children[0]);
    }
    turntable.add(buildProductModel(style, colorHex));
  }

  setModel(item.model_style, item.color_hex);

  const resetBtn = options.resetBtnId ? document.getElementById(options.resetBtnId) : null;
  if (resetBtn) {
    resetBtn.addEventListener("click", () => {
      camera.position.set(2.6, 1.7, 3.4);
      controls.target.set(0, 0.05, 0);
      controls.update();
    });
  }

  const ro = new ResizeObserver((entries) => {
    for (const entry of entries) {
      const w = Math.max(entry.contentRect.width, 200);
      const h = Math.max(entry.contentRect.height, 200);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    }
  });
  ro.observe(container);

  const timer = new THREE.Timer();
  timer.connect(document);

  function animate() {
    timer.update();
    const dt = timer.getDelta();
    turntable.rotation.y += dt * 0.35;
    controls.update(dt);
    renderer.render(scene, camera);
  }
  renderer.setAnimationLoop(animate);

  return {
    updateModel(style, colorHex) {
      setModel(style, colorHex);
    },
    destroy() {
      ro.disconnect();
      renderer.setAnimationLoop(null);
      renderer.dispose();
    },
  };
}
