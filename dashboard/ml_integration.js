/* ══════════════════════════════════════════════════════════════
   ml_integration.js  — v3 (live API + fallback + auto-refresh)
   ──────────────────────────────────────────────────────────────
   Tries to fetch from Flask API (http://localhost:5000).
   If the API is not running, silently falls back to
   hardcoded data so the dashboard never breaks.
   ══════════════════════════════════════════════════════════════ */

// ───────────────────────────────────────────
//  API ENDPOINTS  (your Flask backend)
// ───────────────────────────────────────────
const ML_FILES = {
  forecast : 'http://localhost:5000/api/forecast',
  metrics  : 'http://localhost:5000/api/metrics',
  refresh  : 'http://localhost:5000/api/refresh',
};

// ───────────────────────────────────────────
//  FALLBACK DATA (used when API is offline)
// ───────────────────────────────────────────
const ML_METRICS_FALLBACK = {
  "forecasting": {
    "Python": {
      "ARIMA":   { "RMSE": 418.05,  "MAE": 409.64, "MAPE": 45.9   },
      "Prophet": { "RMSE": 1062.31, "MAE": 768.73,  "MAPE": 110.71 }
    },
    "Sql": {
      "ARIMA":   { "RMSE": 257.47, "MAE": 257.36, "MAPE": 38.9  },
      "Prophet": { "RMSE": 495.08, "MAE": 414.01, "MAPE": 80.18 }
    },
    "Aws": {
      "ARIMA":   { "RMSE": 117.32, "MAE": 117.15, "MAPE": 52.31  },
      "Prophet": { "RMSE": 225.85, "MAE": 190.29, "MAPE": 114.21 }
    },
    "Kubernetes": {
      "ARIMA":   { "RMSE": 279.38, "MAE": 263.11, "MAPE": 46.62  },
      "Prophet": { "RMSE": 701.22, "MAE": 502.37, "MAPE": 108.16 }
    },
    "Docker": {
      "ARIMA":   { "RMSE": 418.05,  "MAE": 409.64, "MAPE": 45.9   },
      "Prophet": { "RMSE": 1062.31, "MAE": 768.73,  "MAPE": 110.71 }
    }
  },
  "classification": {
    "Logistic Regression": {
      "CV Accuracy": 98.27, "Accuracy": 98.27,
      "Precision": 1.0, "Recall": 0.9801, "F1": 0.99, "AUC-ROC": 0.9903
    },
    "Random Forest": {
      "CV Accuracy": 98.33, "Accuracy": 98.37,
      "Precision": 1.0, "Recall": 0.9813, "F1": 0.9906, "AUC-ROC": 0.9943
    },
    "Gradient Boosting": {
      "CV Accuracy": 98.62, "Accuracy": 98.62,
      "Precision": 0.9994, "Recall": 0.9848, "F1": 0.992, "AUC-ROC": 0.9955
    }
  }
};

const ML_FORECAST_FALLBACK = [
  { "month": "2026-05",
    "Python_ARIMA": 580,  "Python_Prophet": 287,
    "Sql_ARIMA": 527,     "Sql_Prophet": 190,
    "Aws_ARIMA": 315,     "Aws_Prophet": 28,
    "Kubernetes_ARIMA": 244, "Kubernetes_Prophet": 184,
    "Docker_ARIMA": 580,  "Docker_Prophet": 287 },
  { "month": "2026-06",
    "Python_ARIMA": 427,  "Python_Prophet": 0,
    "Sql_ARIMA": 428,     "Sql_Prophet": 0,
    "Aws_ARIMA": 197,     "Aws_Prophet": 0,
    "Kubernetes_ARIMA": 89, "Kubernetes_Prophet": 0,
    "Docker_ARIMA": 427,  "Docker_Prophet": 0 },
  { "month": "2026-07",
    "Python_ARIMA": 277,  "Python_Prophet": 0,
    "Sql_ARIMA": 366,     "Sql_Prophet": 0,
    "Aws_ARIMA": 264,     "Aws_Prophet": 0,
    "Kubernetes_ARIMA": null, "Kubernetes_Prophet": 0,
    "Docker_ARIMA": 277,  "Docker_Prophet": 0 }
];

// ───────────────────────────────────────────
//  SHARED STATE
// ───────────────────────────────────────────
const ML = {
  forecast  : null,
  metrics   : null,
  loaded    : false,
  usingLive : false,   // true = data came from API, false = fallback
  charts    : {},
};

const ML_SKILL_COLORS = {
  Python     : '#00d4ff',
  Sql        : '#ffb800',
  Aws        : '#00ff9d',
  Kubernetes : '#b48eff',
  Docker     : '#ff6b6b',
};

// Auto-refresh interval handle
let ML_REFRESH_TIMER = null;
const ML_REFRESH_INTERVAL_MS = 5 * 60 * 1000;   // 5 minutes

// ───────────────────────────────────────────
//  FETCH WITH TIMEOUT HELPER
// ───────────────────────────────────────────
async function fetchJSON(url, timeoutMs = 4000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetch(url, { signal: controller.signal });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } finally {
    clearTimeout(timer);
  }
}

// ───────────────────────────────────────────
//  LOAD DATA — API first, fallback if offline
// ───────────────────────────────────────────
async function loadMLData() {
  showMLLoading(true);
  updateStatusBadge('loading');

  try {
    // Try live API
    const [forecast, metrics] = await Promise.all([
      fetchJSON(ML_FILES.forecast),
      fetchJSON(ML_FILES.metrics),
    ]);
    ML.forecast   = forecast;
    ML.metrics    = metrics;
    ML.usingLive  = true;
    ML.loaded     = true;
    updateStatusBadge('live');
    console.log('[ML] Data loaded from live API ✓');

  } catch (err) {
    // Fall back to hardcoded data silently
    ML.forecast   = ML_FORECAST_FALLBACK;
    ML.metrics    = ML_METRICS_FALLBACK;
    ML.usingLive  = false;
    ML.loaded     = true;
    updateStatusBadge('fallback');
    console.warn('[ML] API unavailable — using fallback data. Start Flask with: python app.py');
  }

  showMLLoading(false);
  renderMLTab();

  // Start auto-refresh timer (only once)
  if (!ML_REFRESH_TIMER) {
    ML_REFRESH_TIMER = setInterval(silentRefresh, ML_REFRESH_INTERVAL_MS);
  }
}

// ───────────────────────────────────────────
//  SILENT AUTO-REFRESH (every 5 min)
// ───────────────────────────────────────────
async function silentRefresh() {
  try {
    const [forecast, metrics] = await Promise.all([
      fetchJSON(ML_FILES.forecast),
      fetchJSON(ML_FILES.metrics),
    ]);
    ML.forecast  = forecast;
    ML.metrics   = metrics;
    ML.usingLive = true;
    updateStatusBadge('live');
    renderMLTab();
    console.log('[ML] Auto-refreshed from API ✓');
  } catch {
    // API still offline — keep showing existing data, don't re-render
    updateStatusBadge('fallback');
  }
}

// ───────────────────────────────────────────
//  MANUAL REFRESH BUTTON HANDLER
// ───────────────────────────────────────────
async function refreshMLData() {
  const btn = document.getElementById('ml-refresh-btn');
  if (btn) { btn.disabled = true; btn.textContent = '⟳ Refreshing…'; }
  updateStatusBadge('loading');

  try {
    // Tell Flask to re-run the ML pipeline
    await fetch(ML_FILES.refresh, { method: 'POST' });
    console.log('[ML] Pipeline re-run triggered ✓');
  } catch {
    console.warn('[ML] Could not trigger pipeline re-run (API offline)');
  }

  // Re-fetch data regardless
  ML.loaded = false;
  await loadMLData();

  if (btn) { btn.disabled = false; btn.textContent = '⟳ Refresh ML Data'; }
}

// ───────────────────────────────────────────
//  STATUS BADGE
// ───────────────────────────────────────────
function updateStatusBadge(state) {
  const badge = document.getElementById('ml-status-badge');
  if (!badge) return;
  const map = {
    live     : { text: '● Live',     color: '#00ff9d' },
    fallback : { text: '● Offline',  color: '#ffb800' },
    loading  : { text: '◌ Loading…', color: '#5a7a9a' },
  };
  const s = map[state] || map.fallback;
  badge.textContent = s.text;
  badge.style.color = s.color;
}

// ───────────────────────────────────────────
//  LOADING STATE
// ───────────────────────────────────────────
function showMLLoading(on) {
  const el = document.getElementById('ml-loading');
  if (el) el.style.display = on ? 'flex' : 'none';
}

// ───────────────────────────────────────────
//  DESTROY CHART HELPER
// ───────────────────────────────────────────
function destroyMLChart(id) {
  if (ML.charts[id]) { ML.charts[id].destroy(); delete ML.charts[id]; }
}

// ───────────────────────────────────────────
//  MASTER RENDER
// ───────────────────────────────────────────
function renderMLTab() {
  const errEl  = document.getElementById('ml-error');
  const loadEl = document.getElementById('ml-loading');
  if (errEl)  errEl.style.display  = 'none';
  if (loadEl) loadEl.style.display = 'none';

  renderClassificationMetrics();
  renderForecastingMetrics();
  renderForecastChart();
  renderMapeChart();
}

// ═══════════════════════════════════════════
//  1. CLASSIFICATION METRIC CARDS
// ═══════════════════════════════════════════
function renderClassificationMetrics() {
  const container = document.getElementById('ml-classification-cards');
  if (!container) return;

  const modelColors = {
    'Logistic Regression' : '#00d4ff',
    'Random Forest'       : '#00ff9d',
    'Gradient Boosting'   : '#ffb800',
  };

  container.innerHTML = Object.entries(ML.metrics.classification).map(([name, m]) => {
    const color = modelColors[name] || '#b48eff';
    return `
    <div class="ml-metric-card" style="--card-color:${color}">
      <div class="ml-card-label">${name}</div>
      <div class="ml-card-grid">
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${m['CV Accuracy'].toFixed(1)}%</div>
          <div class="ml-stat-key">CV Accuracy</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${m['F1'].toFixed(3)}</div>
          <div class="ml-stat-key">F1 Score</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${m['AUC-ROC'].toFixed(3)}</div>
          <div class="ml-stat-key">AUC-ROC</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${(m['Precision']*100).toFixed(1)}%</div>
          <div class="ml-stat-key">Precision</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${(m['Recall']*100).toFixed(1)}%</div>
          <div class="ml-stat-key">Recall</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${m['Accuracy'].toFixed(1)}%</div>
          <div class="ml-stat-key">Test Acc.</div>
        </div>
      </div>
      <div class="ml-card-bar-wrap">
        <div class="ml-card-bar" style="width:${m['AUC-ROC']*100}%;background:${color}"></div>
      </div>
    </div>`;
  }).join('');
}

// ═══════════════════════════════════════════
//  2. FORECASTING METRIC CARDS
// ═══════════════════════════════════════════
function renderForecastingMetrics() {
  const container = document.getElementById('ml-forecasting-cards');
  if (!container) return;

  container.innerHTML = Object.entries(ML.metrics.forecasting).map(([skill, models]) => {
    const color = ML_SKILL_COLORS[skill] || '#b48eff';
    const [bestModel, bestStats] = Object.entries(models)
      .sort((a, b) => a[1].MAPE - b[1].MAPE)[0];
    const arima   = models.ARIMA;
    const prophet = models.Prophet;

    return `
    <div class="ml-metric-card" style="--card-color:${color}">
      <div class="ml-card-label">${skill}</div>
      <div class="ml-card-grid">
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${arima.MAPE.toFixed(1)}%</div>
          <div class="ml-stat-key">ARIMA MAPE</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${arima.RMSE.toFixed(0)}</div>
          <div class="ml-stat-key">ARIMA RMSE</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${prophet.MAPE.toFixed(1)}%</div>
          <div class="ml-stat-key">Prophet MAPE</div>
        </div>
        <div class="ml-stat">
          <div class="ml-stat-val" style="color:${color}">${prophet.RMSE.toFixed(0)}</div>
          <div class="ml-stat-key">Prophet RMSE</div>
        </div>
      </div>
      <div class="ml-best-badge" style="border-color:${color};color:${color}">
        ✓ Best: ${bestModel} (MAPE ${bestStats.MAPE.toFixed(1)}%)
      </div>
      <div class="ml-card-bar-wrap">
        <div class="ml-card-bar" style="width:${Math.max(0,100-bestStats.MAPE)}%;background:${color}"></div>
      </div>
    </div>`;
  }).join('');
}

// ═══════════════════════════════════════════
//  3. FORECAST LINE CHART
// ═══════════════════════════════════════════
function renderForecastChart() {
  destroyMLChart('ml-forecast');
  const ctx = document.getElementById('ml-forecast-chart');
  if (!ctx) return;

  const SKILLS       = ['Python','Sql','Aws','Kubernetes','Docker'];
  const histMonths   = ["Oct '25","Nov '25","Dec '25","Jan '26","Feb '26","Mar '26","Apr '26"];
  const futureMonths = ["May '26","Jun '26","Jul '26"];
  const allLabels    = [...histMonths, ...futureMonths];

  const datasets = [];

  SKILLS.forEach(skill => {
    const color = ML_SKILL_COLORS[skill];

    const hist = (typeof DATA !== 'undefined' && DATA.skill_trends && DATA.skill_trends[skill])
      ? DATA.skill_trends[skill].map(d => d.count)
      : new Array(7).fill(null);

    const fore = ML.forecast.map(r => {
      const v = r[`${skill}_ARIMA`];
      return (typeof v === 'number' && v > 0) ? v : null;
    });

    // Solid historical line
    datasets.push({
      label                : skill,
      data                 : [...hist, null, null, null],
      borderColor          : color,
      backgroundColor      : color + '15',
      borderWidth          : 2.5,
      pointRadius          : 5,
      pointBackgroundColor : color,
      pointBorderColor     : '#050a0f',
      pointBorderWidth     : 2,
      fill                 : false,
      tension              : 0.25,
    });

    // Dashed forecast line — bridge from last historical point
    const bridge  = hist[hist.length - 1] ?? null;
    const foreExt = [bridge, ...fore];
    const nullPad = new Array(hist.length - 1).fill(null);

    datasets.push({
      label                : `${skill} forecast`,
      data                 : [...nullPad, ...foreExt],
      borderColor          : color,
      backgroundColor      : 'transparent',
      borderWidth          : 2,
      borderDash           : [6, 4],
      pointRadius          : 4,
      pointBackgroundColor : '#050a0f',
      pointBorderColor     : color,
      pointBorderWidth     : 2,
      fill                 : false,
      tension              : 0.25,
    });
  });

  ML.charts['ml-forecast'] = new Chart(ctx, {
    type : 'line',
    data : { labels: allLabels, datasets },
    options: {
      responsive          : true,
      maintainAspectRatio : false,
      interaction         : { mode: 'index', intersect: false },
      plugins: {
        legend: {
          position : 'bottom',
          labels   : {
            color          : '#5a7a9a',
            usePointStyle  : true,
            pointStyleWidth: 10,
            padding        : 14,
            font           : { size: 10 },
            filter         : item => !item.text.includes('forecast'),
          },
        },
        tooltip: {
          backgroundColor : '#0c1520',
          borderColor     : '#1a2f45',
          borderWidth     : 1,
          titleColor      : '#00d4ff',
          bodyColor       : '#e2e8f0',
          callbacks: {
            label: c => {
              if (c.parsed.y === null) return null;
              const isFore = c.dataset.label.includes('forecast');
              return `  ${c.dataset.label.replace(' forecast','')}${isFore?' ▶':''}: ${c.parsed.y.toLocaleString()}`;
            },
          },
        },
      },
      scales: {
        x: {
          grid : { color: 'rgba(26,47,69,0.3)' },
          ticks: { color: '#5a7a9a', maxRotation: 20, font: { size: 10 } },
        },
        y: {
          grid : { color: 'rgba(26,47,69,0.4)' },
          ticks: {
            color   : '#5a7a9a',
            callback: v => v >= 1000 ? (v/1000).toFixed(1)+'k' : v,
          },
          title: { display: true, text: '# Job Postings', color: '#5a7a9a', font: { size: 10 } },
        },
      },
    },
  });
}

// ═══════════════════════════════════════════
//  4. MAPE COMPARISON BAR CHART
// ═══════════════════════════════════════════
function renderMapeChart() {
  destroyMLChart('ml-mape');
  const ctx = document.getElementById('ml-mape-chart');
  if (!ctx) return;

  const skills      = Object.keys(ML.metrics.forecasting);
  const arimaMape   = skills.map(s => ML.metrics.forecasting[s].ARIMA.MAPE);
  const prophetMape = skills.map(s => ML.metrics.forecasting[s].Prophet.MAPE);

  ML.charts['ml-mape'] = new Chart(ctx, {
    type : 'bar',
    data : {
      labels  : skills,
      datasets: [
        {
          label          : 'ARIMA MAPE %',
          data           : arimaMape,
          backgroundColor: '#00d4ff55',
          borderColor    : '#00d4ff',
          borderWidth    : 1.5,
          borderRadius   : 4,
        },
        {
          label          : 'Prophet MAPE %',
          data           : prophetMape,
          backgroundColor: '#ffb80055',
          borderColor    : '#ffb800',
          borderWidth    : 1.5,
          borderRadius   : 4,
        },
      ],
    },
    options: {
      responsive          : true,
      maintainAspectRatio : false,
      plugins: {
        legend: {
          position: 'bottom',
          labels  : { color: '#5a7a9a', usePointStyle: true, pointStyleWidth: 8, padding: 14, font: { size: 10 } },
        },
        tooltip: {
          backgroundColor : '#0c1520',
          borderColor     : '#1a2f45',
          borderWidth     : 1,
          titleColor      : '#00d4ff',
          bodyColor       : '#e2e8f0',
          callbacks       : { label: c => `  ${c.dataset.label}: ${c.parsed.y.toFixed(1)}%` },
        },
      },
      scales: {
        x: { grid: { display: false }, ticks: { color: '#e2e8f0', font: { size: 11 } } },
        y: {
          grid : { color: 'rgba(26,47,69,0.4)' },
          ticks: { color: '#5a7a9a', callback: v => v + '%' },
          title: { display: true, text: 'MAPE (%)', color: '#5a7a9a', font: { size: 10 } },
        },
      },
    },
  });
}

// ───────────────────────────────────────────
//  PATCH switchTab TO HANDLE 'ml' TAB
// ───────────────────────────────────────────
(function patchSwitchTab() {
  const orig = window.switchTab;
  window.switchTab = function(name, btn) {
    if (typeof orig === 'function') orig(name, btn);

    if (name === 'ml') {
      document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      const panel = document.getElementById('tab-ml');
      if (panel) panel.classList.add('active');
      if (btn) btn.classList.add('active');

      if (!ML.loaded) {
        // First visit — fetch data
        setTimeout(() => loadMLData(), 50);
      } else {
        // Already loaded — just re-render charts (handles tab resize issues)
        setTimeout(() => renderMLTab(), 50);
      }
    }
  };
})();