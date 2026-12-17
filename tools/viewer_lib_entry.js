// Bundled by esbuild into viewer_lib.js (inlined into docs/viewer.html, so the page works offline).
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { STLLoader } from 'three/examples/jsm/loaders/STLLoader.js';
window.THREE = THREE;
window.OrbitControls = OrbitControls;
window.STLLoader = STLLoader;
