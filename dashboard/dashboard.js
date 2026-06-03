/* ══════════════════════════════════════════════════════════════
   dashboard.js
   Skill Demand Intelligence Dashboard — Chart Logic & Filters
   Cummins College of Engineering for Women, Pune — IT Capstone
══════════════════════════════════════════════════════════════ */

// ═══════════════════════════════════════════
//   DATA
// ═══════════════════════════════════════════
const DATA = {"monthly": [{"month": "2025-10", "count": 950}, {"month": "2025-11", "count": 1596}, {"month": "2025-12", "count": 1691}, {"month": "2026-01", "count": 1642}, {"month": "2026-02", "count": 1506}, {"month": "2026-03", "count": 1720}, {"month": "2026-04", "count": 708}], "skill_trends": {"Python": [{"month": "2025-10", "count": 913}, {"month": "2025-11", "count": 1518}, {"month": "2025-12", "count": 1625}, {"month": "2026-01", "count": 1576}, {"month": "2026-02", "count": 1456}, {"month": "2026-03", "count": 1646}, {"month": "2026-04", "count": 685}], "Docker": [{"month": "2025-10", "count": 913}, {"month": "2025-11", "count": 1518}, {"month": "2025-12", "count": 1625}, {"month": "2026-01", "count": 1576}, {"month": "2026-02", "count": 1456}, {"month": "2026-03", "count": 1646}, {"month": "2026-04", "count": 685}], "Sql": [{"month": "2025-10", "count": 619}, {"month": "2025-11", "count": 1001}, {"month": "2025-12", "count": 1068}, {"month": "2026-01", "count": 1072}, {"month": "2026-02", "count": 956}, {"month": "2026-03", "count": 1101}, {"month": "2026-04", "count": 465}], "Kubernetes": [{"month": "2025-10", "count": 603}, {"month": "2025-11", "count": 992}, {"month": "2025-12", "count": 1073}, {"month": "2026-01", "count": 1047}, {"month": "2026-02", "count": 981}, {"month": "2026-03", "count": 1071}, {"month": "2026-04", "count": 461}], "Aws": [{"month": "2025-10", "count": 202}, {"month": "2025-11", "count": 337}, {"month": "2025-12", "count": 381}, {"month": "2026-01", "count": 361}, {"month": "2026-02", "count": 336}, {"month": "2026-03", "count": 423}, {"month": "2026-04", "count": 147}], "Azure": [{"month": "2025-10", "count": 205}, {"month": "2025-11", "count": 357}, {"month": "2025-12", "count": 364}, {"month": "2026-01", "count": 354}, {"month": "2026-02", "count": 338}, {"month": "2026-03", "count": 363}, {"month": "2026-04", "count": 156}]}, "city_data": [{"city": "Bengaluru", "count": 1111}, {"city": "Mumbai", "count": 1039}, {"city": "Hyderabad", "count": 1029}, {"city": "Delhi", "count": 1012}, {"city": "Kolkata", "count": 559}, {"city": "Ahmedabad", "count": 535}, {"city": "Jaipur", "count": 532}, {"city": "Kochi", "count": 526}, {"city": "Chennai", "count": 520}, {"city": "Noida", "count": 512}, {"city": "Pan India (Remote)", "count": 512}, {"city": "Pune", "count": 494}, {"city": "Remote", "count": 489}, {"city": "Gurugram", "count": 475}], "skill_data": [{"skill": "Python", "count": 9419, "col": "skill_python"}, {"skill": "Docker", "count": 9419, "col": "skill_docker"}, {"skill": "Sql", "count": 6282, "col": "skill_sql"}, {"skill": "Kubernetes", "count": 6228, "col": "skill_kubernetes"}, {"skill": "Terraform", "count": 3125, "col": "skill_terraform"}, {"skill": "R", "count": 3044, "col": "skill_r"}, {"skill": "Aws", "count": 2187, "col": "skill_aws"}, {"skill": "Aws Emr", "count": 2178, "col": "skill_aws_emr"}, {"skill": "Azure", "count": 2137, "col": "skill_azure"}, {"skill": "Redshift", "count": 2129, "col": "skill_redshift"}, {"skill": "Aws Glue", "count": 2120, "col": "skill_aws_glue"}, {"skill": "Bigquery", "count": 2113, "col": "skill_bigquery"}, {"skill": "Azure Databricks", "count": 2113, "col": "skill_azure_databricks"}, {"skill": "Aws S3", "count": 2109, "col": "skill_aws_s3"}, {"skill": "Azure Data Factory", "count": 2098, "col": "skill_azure_data_factory"}, {"skill": "Agile", "count": 2079, "col": "skill_agile"}, {"skill": "Stakeholder Management", "count": 2067, "col": "skill_stakeholder_management"}, {"skill": "Scrum", "count": 2056, "col": "skill_scrum"}, {"skill": "Gcp", "count": 2042, "col": "skill_gcp"}, {"skill": "Problem Solving", "count": 2023, "col": "skill_problem_solving"}, {"skill": "Communication", "count": 1995, "col": "skill_communication"}, {"skill": "Team Collaboration", "count": 1967, "col": "skill_team_collaboration"}, {"skill": "Data Storytelling", "count": 1925, "col": "skill_data_storytelling"}, {"skill": "Postgresql", "count": 1709, "col": "skill_postgresql"}, {"skill": "Mongodb", "count": 1694, "col": "skill_mongodb"}], "seniority": [{"level": "Mid", "count": 7715}, {"level": "Senior", "count": 1152}, {"level": "Principal", "count": 466}, {"level": "Lead", "count": 248}, {"level": "Junior", "count": 232}], "work_mode": [{"mode": "On-site", "count": 3997}, {"mode": "Hybrid", "count": 3867}, {"mode": "Remote", "count": 1949}], "employment_type": [{"type": "Full-time", "count": 5896}, {"type": "Contract", "count": 1983}, {"type": "Part-time", "count": 1934}], "platform": [{"platform": "Indeed", "count": 3434}, {"platform": "LinkedIn", "count": 3348}, {"platform": "Naukri", "count": 3031}], "salary_by_seniority": [{"level": "Junior", "mean": 6.88, "min": 6.88, "max": 6.88}, {"level": "Mid", "mean": 11.0, "min": 9.0, "max": 13.0}, {"level": "Senior", "mean": 15.88, "min": 15.88, "max": 15.88}, {"level": "Lead", "mean": 15.88, "min": 15.88, "max": 15.88}, {"level": "Principal", "mean": 15.88, "min": 15.88, "max": 15.88}], "skill_by_seniority": [{"level": "Junior", "Python": 222, "Docker": 222, "Sql": 138, "Kubernetes": 149, "Terraform": 70, "R": 63, "Aws": 49, "Aws Emr": 54}, {"level": "Mid", "Python": 7406, "Docker": 7406, "Sql": 4952, "Kubernetes": 4883, "Terraform": 2442, "R": 2388, "Aws": 1787, "Aws Emr": 1757}, {"level": "Senior", "Python": 1099, "Docker": 1099, "Sql": 736, "Kubernetes": 717, "Terraform": 371, "R": 373, "Aws": 233, "Aws Emr": 223}, {"level": "Lead", "Python": 242, "Docker": 242, "Sql": 152, "Kubernetes": 171, "Terraform": 81, "R": 83, "Aws": 43, "Aws Emr": 55}, {"level": "Principal", "Python": 450, "Docker": 450, "Sql": 304, "Kubernetes": 308, "Terraform": 161, "R": 137, "Aws": 75, "Aws Emr": 89}], "cooccurrence": {"labels": ["Python", "Docker", "Sql", "Kubernetes", "Terraform", "R", "Aws", "Aws Emr", "Azure", "Redshift", "Aws Glue", "Bigquery", "Azure Databricks", "Aws S3", "Azure Data Factory", "Agile", "Stakeholder Mgmt", "Scrum", "Gcp", "Problem Solving", "Communication", "Team Collab", "Data Storytelling"], "matrix": [[1.0, 1.0, 0.273, 0.27, 0.14, 0.137, 0.11, 0.109, 0.108, 0.108, 0.107, 0.107, 0.107, 0.107, 0.107, 0.106, 0.106, 0.105, 0.105, 0.104, 0.103, 0.102, 0.101], [1.0, 1.0, 0.273, 0.27, 0.14, 0.137, 0.11, 0.109, 0.108, 0.108, 0.107, 0.107, 0.107, 0.107, 0.107, 0.106, 0.106, 0.105, 0.105, 0.104, 0.103, 0.102, 0.101], [0.273, 0.273, 1.0, 0.072, 0.037, 0.503, 0.038, 0.015, 0.025, 0.023, 0.037, 0.021, 0.027, 0.03, 0.023, 0.011, 0.021, 0.049, 0.018, 0.025, 0.02, 0.05, 0.024], [0.27, 0.27, 0.072, 1.0, 0.519, 0.04, 0.038, 0.031, 0.033, 0.037, 0.014, 0.043, 0.03, 0.044, 0.038, 0.026, 0.015, 0.021, 0.023, 0.037, 0.025, 0.035, 0.027], [0.14, 0.14, 0.037, 0.519, 1.0, 0.03, 0.011, 0.007, -0.0, 0.009, -0.0, 0.029, 0.029, 0.028, 0.009, 0.02, 0.016, 0.011, 0.001, 0.023, 0.007, 0.01, 0.008], [0.137, 0.137, 0.503, 0.04, 0.03, 1.0, 0.026, 0.016, 0.019, -0.003, 0.01, 0.014, 0.011, 0.01, 0.025, 0.011, 0.008, 0.034, -0.0, 0.013, 0.009, 0.005, 0.017], [0.11, 0.11, 0.038, 0.038, 0.011, 0.026, 1.0, 0.005, -0.017, -0.008, -0.004, -0.01, -0.01, -0.005, -0.012, 0.007, 0.021, 0.008, -0.028, -0.008, 0.003, 0.027, 0.005], [0.109, 0.109, 0.015, 0.031, 0.007, 0.016, 0.005, 1.0, -0.005, 0.005, -0.009, -0.001, -0.011, 0.011, -0.009, -0.001, 0.001, -0.004, -0.019, 0.021, 0.031, 0.013, 0.012], [0.108, 0.108, 0.025, 0.033, -0.0, 0.019, -0.017, -0.005, 1.0, -0.011, -0.009, -0.008, -0.006, -0.007, -0.019, 0.026, 0.014, 0.011, -0.008, 0.001, 0.014, 0.009, -0.004], [0.108, 0.108, 0.023, 0.037, 0.009, -0.003, -0.008, 0.005, -0.011, 1.0, -0.016, 0.003, -0.002, -0.014, 0.004, 0.013, -0.012, 0.025, -0.016, 0.013, 0.022, 0.003, -0.004], [0.107, 0.107, 0.037, 0.014, -0.0, 0.01, -0.004, -0.009, -0.009, -0.016, 1.0, -0.014, -0.012, 0.001, -0.009, 0.023, 0.006, 0.03, -0.003, 0.004, 0.001, 0.012, 0.008], [0.107, 0.107, 0.021, 0.043, 0.029, 0.014, -0.01, -0.001, -0.008, 0.003, -0.014, 1.0, -0.013, -0.008, -0.008, 0.023, 0.01, 0.009, -0.012, 0.023, 0.012, 0.008, 0.0], [0.107, 0.107, 0.027, 0.03, 0.029, 0.011, -0.01, -0.011, -0.006, -0.002, -0.012, -0.013, 1.0, -0.006, -0.015, 0.034, 0.013, 0.011, 0.001, -0.001, 0.015, 0.013, 0.016], [0.107, 0.107, 0.03, 0.044, 0.028, 0.01, -0.005, 0.011, -0.007, -0.014, 0.001, -0.008, -0.006, 1.0, 0.006, 0.002, 0.005, 0.019, -0.019, 0.012, 0.001, 0.011, 0.018], [0.107, 0.107, 0.023, 0.038, 0.009, 0.025, -0.012, -0.009, -0.019, 0.004, -0.009, -0.008, -0.015, 0.006, 1.0, -0.005, 0.011, 0.013, -0.003, 0.028, -0.004, 0.024, 0.015], [0.106, 0.106, 0.011, 0.026, 0.02, 0.011, 0.007, -0.001, 0.026, 0.013, 0.023, 0.023, 0.034, 0.002, -0.005, 1.0, -0.114, -0.13, 0.022, -0.109, -0.127, -0.114, -0.111], [0.106, 0.106, 0.021, 0.015, 0.016, 0.008, 0.021, 0.001, 0.014, -0.012, 0.006, 0.01, 0.013, 0.005, 0.011, -0.114, 1.0, -0.118, -0.003, -0.14, -0.128, -0.131, -0.101], [0.105, 0.105, 0.049, 0.021, 0.011, 0.034, 0.008, -0.004, 0.011, 0.025, 0.03, 0.009, 0.011, 0.019, 0.013, -0.13, -0.118, 1.0, 0.009, -0.119, -0.126, -0.114, -0.109], [0.105, 0.105, 0.018, 0.023, 0.001, -0.0, -0.028, -0.019, -0.008, -0.016, -0.003, -0.012, 0.001, -0.019, -0.003, 0.022, -0.003, 0.009, 1.0, 0.024, 0.015, -0.001, 0.007], [0.104, 0.104, 0.025, 0.037, 0.023, 0.013, -0.008, 0.021, 0.001, 0.013, 0.004, 0.023, -0.001, 0.012, 0.028, -0.109, -0.14, -0.119, 0.024, 1.0, -0.103, -0.117, -0.113], [0.103, 0.103, 0.02, 0.025, 0.007, 0.009, 0.003, 0.031, 0.014, 0.022, 0.001, 0.012, 0.015, 0.001, -0.004, -0.127, -0.128, -0.126, 0.015, -0.103, 1.0, -0.119, -0.121], [0.102, 0.102, 0.05, 0.035, 0.01, 0.005, 0.027, 0.013, 0.009, 0.003, 0.012, 0.008, 0.013, 0.011, 0.024, -0.114, -0.131, -0.114, -0.001, -0.117, -0.119, 1.0, -0.135], [0.101, 0.101, 0.024, 0.027, 0.008, 0.017, 0.005, 0.012, -0.004, -0.004, 0.008, 0.0, 0.016, 0.018, 0.015, -0.111, -0.101, -0.109, 0.007, -0.113, -0.121, -0.135, 1.0]]}, "job_titles": [{"title": "Machine Learning Engineer", "count": 472}, {"title": "Cloud Engineer", "count": 281}, {"title": "Data Pipeline Engineer", "count": 272}, {"title": "Big Data Engineer", "count": 270}, {"title": "Data Analyst", "count": 266}, {"title": "Sql Developer", "count": 265}, {"title": "Spark Engineer", "count": 261}, {"title": "Devops Engineer", "count": 255}, {"title": "Data Architect", "count": 251}, {"title": "Hadoop Developer", "count": 250}, {"title": "Senior Data Analyst", "count": 249}, {"title": "Etl Developer", "count": 248}], "filtered_skills": {"All": {"Python": 9419, "Docker": 9419, "Sql": 6282, "Kubernetes": 6228, "Terraform": 3125, "R": 3044, "Aws": 2187, "Aws Emr": 2178, "Azure": 2137, "Redshift": 2129, "Aws Glue": 2120, "Bigquery": 2113, "Azure Databricks": 2109, "Aws S3": 2109, "Azure Data Factory": 2098, "Agile": 2079, "Stakeholder Management": 2067, "Scrum": 2056, "Gcp": 2042, "Problem Solving": 2023, "Communication": 1995, "Team Collaboration": 1967, "Data Storytelling": 1925, "Postgresql": 1709, "Mongodb": 1694}, "Junior": {"Python": 222, "Docker": 222, "Sql": 138, "Kubernetes": 149, "Terraform": 70, "R": 63, "Aws": 49, "Aws Emr": 54, "Azure": 45, "Redshift": 41, "Aws Glue": 49, "Bigquery": 47, "Azure Databricks": 48, "Aws S3": 38, "Azure Data Factory": 40, "Agile": 49, "Stakeholder Management": 47, "Scrum": 52, "Gcp": 38, "Problem Solving": 52, "Communication": 42, "Team Collaboration": 46, "Data Storytelling": 45, "Postgresql": 31, "Mongodb": 40}, "Mid": {"Python": 7406, "Docker": 7406, "Sql": 4952, "Kubernetes": 4883, "Terraform": 2442, "R": 2388, "Aws": 1787, "Aws Emr": 1757, "Azure": 1742, "Redshift": 1703, "Aws Glue": 1738, "Bigquery": 1723, "Azure Databricks": 1728, "Aws S3": 1725, "Azure Data Factory": 1680, "Agile": 1652, "Stakeholder Management": 1634, "Scrum": 1601, "Gcp": 1640, "Problem Solving": 1574, "Communication": 1587, "Team Collaboration": 1525, "Data Storytelling": 1511, "Postgresql": 1377, "Mongodb": 1343}, "Senior": {"Python": 1099, "Docker": 1099, "Sql": 736, "Kubernetes": 717, "Terraform": 371, "R": 373, "Aws": 233, "Aws Emr": 223, "Azure": 214, "Redshift": 220, "Aws Glue": 203, "Bigquery": 215, "Azure Databricks": 205, "Aws S3": 207, "Azure Data Factory": 217, "Agile": 236, "Stakeholder Management": 256, "Scrum": 236, "Gcp": 236, "Problem Solving": 231, "Communication": 222, "Team Collaboration": 248, "Data Storytelling": 211, "Postgresql": 213, "Mongodb": 210}, "Lead": {"Python": 242, "Docker": 242, "Sql": 152, "Kubernetes": 171, "Terraform": 81, "R": 83, "Aws": 43, "Aws Emr": 55, "Azure": 49, "Redshift": 51, "Aws Glue": 41, "Bigquery": 49, "Azure Databricks": 42, "Aws S3": 44, "Azure Data Factory": 60, "Agile": 53, "Stakeholder Management": 45, "Scrum": 58, "Gcp": 46, "Problem Solving": 64, "Communication": 47, "Team Collaboration": 54, "Data Storytelling": 48, "Postgresql": 25, "Mongodb": 34}, "Principal": {"Python": 450, "Docker": 450, "Sql": 304, "Kubernetes": 308, "Terraform": 161, "R": 137, "Aws": 75, "Aws Emr": 89, "Azure": 87, "Redshift": 114, "Aws Glue": 89, "Bigquery": 79, "Azure Databricks": 86, "Aws S3": 95, "Azure Data Factory": 101, "Agile": 89, "Stakeholder Management": 85, "Scrum": 109, "Gcp": 82, "Problem Solving": 102, "Communication": 97, "Team Collaboration": 94, "Data Storytelling": 110, "Postgresql": 63, "Mongodb": 67}}, "filtered_monthly": {"All": [{"month": "2025-10", "count": 950}, {"month": "2025-11", "count": 1596}, {"month": "2025-12", "count": 1691}, {"month": "2026-01", "count": 1642}, {"month": "2026-02", "count": 1506}, {"month": "2026-03", "count": 1720}, {"month": "2026-04", "count": 708}], "Junior": [{"month": "2025-10", "count": 17}, {"month": "2025-11", "count": 48}, {"month": "2025-12", "count": 42}, {"month": "2026-01", "count": 33}, {"month": "2026-02", "count": 30}, {"month": "2026-03", "count": 47}, {"month": "2026-04", "count": 15}], "Mid": [{"month": "2025-10", "count": 749}, {"month": "2025-11", "count": 1256}, {"month": "2025-12", "count": 1315}, {"month": "2026-01", "count": 1312}, {"month": "2026-02", "count": 1184}, {"month": "2026-03", "count": 1342}, {"month": "2026-04", "count": 557}], "Senior": [{"month": "2025-10", "count": 108}, {"month": "2025-11", "count": 179}, {"month": "2025-12", "count": 204}, {"month": "2026-01", "count": 181}, {"month": "2026-02", "count": 179}, {"month": "2026-03", "count": 214}, {"month": "2026-04", "count": 87}], "Lead": [{"month": "2025-10", "count": 28}, {"month": "2025-11", "count": 38}, {"month": "2025-12", "count": 52}, {"month": "2026-01", "count": 36}, {"month": "2026-02", "count": 45}, {"month": "2026-03", "count": 37}, {"month": "2026-04", "count": 12}], "Principal": [{"month": "2025-10", "count": 48}, {"month": "2025-11", "count": 75}, {"month": "2025-12", "count": 78}, {"month": "2026-01", "count": 80}, {"month": "2026-02", "count": 68}, {"month": "2026-03", "count": 80}, {"month": "2026-04", "count": 37}]}, "top8_labels": ["Python", "Docker", "Sql", "Kubernetes", "Terraform", "R", "Aws", "Aws Emr"]};

// ═══════════════════════════════════════════
//   CONSTANTS
// ═══════════════════════════════════════════
const MONTHS = ["Oct '25","Nov '25","Dec '25","Jan '26","Feb '26","Mar '26","Apr '26"];
const COLORS = {
  cyan:'#00d4ff', amber:'#ffb800', green:'#00ff9d',
  purple:'#b48eff', coral:'#ff6b6b', teal:'#00b4d8',
  orange:'#ff9f43', blue:'#54a0ff'
};
const PALETTE = Object.values(COLORS);

let activeFilter = { seniority:'All', workmode:'All', platform:'All', monthEnd:6 };

// ═══════════════════════════════════════════
//   CHART.JS DEFAULTS
// ═══════════════════════════════════════════
Chart.defaults.color = '#5a7a9a';
Chart.defaults.font.family = "'JetBrains Mono', monospace";
Chart.defaults.font.size = 11;

const chartInstances = {};

function destroyChart(id) {
  if (chartInstances[id]) { chartInstances[id].destroy(); delete chartInstances[id]; }
}

// ═══════════════════════════════════════════
//   FILTER LOGIC
// ═══════════════════════════════════════════
function setFilter(type, val, el) {
  el.closest('.pill-group').querySelectorAll('.pill')
    .forEach(p => p.classList.remove('active'));
  el.classList.add('active');
  activeFilter[type] = val;
  refreshAllCharts();
}

function updateMonthSlider(el) {
  const val = parseInt(el.value);
  activeFilter.monthEnd = val;
  const monthNames = ["Oct '25","Nov '25","Dec '25","Jan '26","Feb '26","Mar '26","Apr '26"];
  const pct = val / 6 * 100;
  el.style.setProperty('--pct', pct + '%');
  document.getElementById('month-label').textContent =
    `Up to ${monthNames[val]} (${val + 1} month${val ? 's' : ''})`;
  refreshAllCharts();
}

function getFilteredMonthly() {
  const key = activeFilter.seniority;
  const all = DATA.filtered_monthly[key] || DATA.filtered_monthly['All'];
  return all.slice(0, activeFilter.monthEnd + 1);
}

function getFilteredSkills() {
  return DATA.filtered_skills[activeFilter.seniority] || DATA.filtered_skills['All'];
}

function getTotalFromFiltered() {
  return getFilteredMonthly().reduce((s, d) => s + d.count, 0);
}

// ═══════════════════════════════════════════
//   TREND LINE CHART
// ═══════════════════════════════════════════
function renderTrend() {
  destroyChart('trend');
  const fd     = getFilteredMonthly();
  const labels = fd.map(d => MONTHS[DATA.monthly.findIndex(m => m.month === d.month)] || d.month);
  const counts = fd.map(d => d.count);

  const ctx = document.getElementById('trend-chart');
  if (!ctx) return;

  chartInstances['trend'] = new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [{
        label: 'Job Postings',
        data: counts,
        borderColor: COLORS.cyan,
        backgroundColor: 'rgba(0,212,255,0.08)',
        borderWidth: 3,
        pointBackgroundColor: COLORS.cyan,
        pointBorderColor: '#050a0f',
        pointBorderWidth: 2,
        pointRadius: 7,
        fill: true,
        tension: 0.35,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0c1520',
          borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: { label: ctx => `  ${ctx.parsed.y.toLocaleString()} postings` }
        }
      },
      scales: {
        x: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a' } },
        y: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a', callback: v => v.toLocaleString() } }
      }
    }
  });

  document.getElementById('kpi-total').textContent  = getTotalFromFiltered().toLocaleString();
  document.getElementById('stat-total').textContent = getTotalFromFiltered().toLocaleString();
}

// ═══════════════════════════════════════════
//   DONUT CHARTS
// ═══════════════════════════════════════════
function makeDonut(id, labels, values, colors) {
  destroyChart(id);
  const ctx = document.getElementById(id);
  if (!ctx) return;
  chartInstances[id] = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels,
      datasets: [{ data: values, backgroundColor: colors,
        borderColor: '#050a0f', borderWidth: 3, hoverOffset: 6 }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      cutout: '60%',
      layout: { padding: { bottom: 4 } },
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            color: '#a0b8d0', padding: 10,
            usePointStyle: true, pointStyleWidth: 8,
            font: { size: 10, family: "'JetBrains Mono',monospace" },
            boxWidth: 10,
          }
        },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: {
            label: c => {
              const total = c.dataset.data.reduce((a, b) => a + b, 0);
              const pct   = ((c.parsed / total) * 100).toFixed(1);
              return `  ${c.label}: ${c.parsed.toLocaleString()} (${pct}%)`;
            }
          }
        }
      }
    }
  });
}

function renderDonuts() {
  makeDonut('workmode-chart',
    DATA.work_mode.map(d => d.mode),
    DATA.work_mode.map(d => d.count),
    [COLORS.cyan, COLORS.amber, COLORS.green]);

  makeDonut('emptype-chart',
    DATA.employment_type.map(d => d.type),
    DATA.employment_type.map(d => d.count),
    [COLORS.purple, COLORS.coral, COLORS.teal]);

  makeDonut('platform-chart',
    DATA.platform.map(d => d.platform),
    DATA.platform.map(d => d.count),
    [COLORS.amber, COLORS.blue, COLORS.orange]);
}

// ═══════════════════════════════════════════
//   SENIORITY BAR
// ═══════════════════════════════════════════
function renderSeniority() {
  destroyChart('seniority');
  const ctx = document.getElementById('seniority-chart');
  if (!ctx) return;
  const order   = ['Junior','Mid','Senior','Lead','Principal'];
  const ordered = order.map(l => DATA.seniority.find(d => d.level === l) || { level: l, count: 0 });
  chartInstances['seniority'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ordered.map(d => d.level),
      datasets: [{
        data: ordered.map(d => d.count),
        backgroundColor: [COLORS.green, COLORS.cyan, COLORS.amber, COLORS.purple, COLORS.coral],
        borderRadius: 5, borderSkipped: false,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: { label: c => `  ${c.parsed.y.toLocaleString()} postings` }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { color: '#5a7a9a' } },
        y: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a', callback: v => v.toLocaleString() } }
      }
    }
  });
}

// ═══════════════════════════════════════════
//   SALARY BARS (custom HTML)
// ═══════════════════════════════════════════
function renderSalaryBars() {
  const container = document.getElementById('salary-bars');
  if (!container) return;
  const maxSal    = Math.max(...DATA.salary_by_seniority.map(d => d.max));
  const salColors = [COLORS.green, COLORS.cyan, COLORS.amber, COLORS.purple, COLORS.coral];
  container.innerHTML = DATA.salary_by_seniority.map((d, i) => {
    const rangeTxt = d.min === d.max ? `${d.mean} LPA` : `${d.min}–${d.max} LPA`;
    const pct      = (d.mean / maxSal * 100).toFixed(1);
    return `
    <div class="sal-row">
      <span class="sal-label">${d.level}</span>
      <div class="sal-bar-bg">
        <div class="sal-bar-fill" style="width:${pct}%;background:${salColors[i]}">
          <span>₹${d.mean} LPA</span>
        </div>
      </div>
      <span class="sal-val">${rangeTxt}</span>
    </div>`;
  }).join('');
}

// ═══════════════════════════════════════════
//   SKILL FREQUENCY (horizontal bar)
// ═══════════════════════════════════════════
function renderSkillFreq() {
  destroyChart('skill-freq');
  const ctx = document.getElementById('skill-freq-chart');
  if (!ctx) return;
  const skillData = getFilteredSkills();
  const entries   = Object.entries(skillData).sort((a, b) => a[1] - b[1]);
  const labels    = entries.map(e => e[0]);
  const vals      = entries.map(e => e[1]);

  const catColors = {
    'Python':'#00d4ff','Docker':'#00d4ff','Sql':'#00d4ff','R':'#00d4ff',
    'Kubernetes':'#ffb800','Terraform':'#ffb800',
    'Aws':'#ff9f43','Aws Emr':'#ff9f43','Aws Glue':'#ff9f43','Aws S3':'#ff9f43','Redshift':'#ff9f43',
    'Azure':'#54a0ff','Azure Databricks':'#54a0ff','Azure Data Factory':'#54a0ff',
    'Bigquery':'#00ff9d','Gcp':'#00ff9d',
    'Postgresql':'#f368e0','Mongodb':'#f368e0',
    'Agile':'#b48eff','Scrum':'#b48eff',
    'Stakeholder Management':'#ff6b6b','Communication':'#ff6b6b',
    'Team Collaboration':'#ff6b6b','Problem Solving':'#ff6b6b','Data Storytelling':'#ff6b6b',
  };
  const bgColors = labels.map(l => catColors[l] || '#00d4ff');

  chartInstances['skill-freq'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        data: vals,
        backgroundColor: bgColors.map(c => c + '99'),
        borderColor: bgColors,
        borderWidth: 1,
        borderRadius: 3,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      indexAxis: 'y',
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: { label: c => `  ${c.parsed.x.toLocaleString()} job postings` }
        }
      },
      scales: {
        x: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a', callback: v => v.toLocaleString() } },
        y: { grid: { display: false }, ticks: { color: '#e2e8f0', font: { size: 10 } } }
      }
    }
  });
}

// ═══════════════════════════════════════════
//   SKILL TREND LINES
// ═══════════════════════════════════════════
function renderSkillTrend() {
  destroyChart('skill-trend');
  const ctx = document.getElementById('skill-trend-chart');
  if (!ctx) return;
  const skillNames = Object.keys(DATA.skill_trends);
  const tColors    = [COLORS.cyan, COLORS.amber, COLORS.green, COLORS.purple, COLORS.coral, COLORS.teal];
  const months     = DATA.monthly.slice(0, activeFilter.monthEnd + 1);
  const labels     = months.map(d => MONTHS[DATA.monthly.indexOf(d)]);

  const datasets = skillNames.map((s, i) => ({
    label: s,
    data: DATA.skill_trends[s].slice(0, activeFilter.monthEnd + 1).map(d => d.count),
    borderColor: tColors[i],
    backgroundColor: 'transparent',
    borderWidth: 2,
    pointRadius: 5,
    pointBackgroundColor: tColors[i],
    pointBorderColor: '#050a0f',
    pointBorderWidth: 2,
    tension: 0.3,
  }));

  chartInstances['skill-trend'] = new Chart(ctx, {
    type: 'line',
    data: { labels, datasets },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { position: 'bottom', labels: { color: '#5a7a9a', usePointStyle: true, pointStyleWidth: 8, padding: 12 } },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0'
        }
      },
      scales: {
        x: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a' } },
        y: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a', callback: v => v.toLocaleString() } }
      }
    }
  });
}

// ═══════════════════════════════════════════
//   CO-OCCURRENCE BARS (custom HTML)
// ═══════════════════════════════════════════
function renderCooc() {
  const body = document.getElementById('cooc-body');
  if (!body) return;

  const top5       = DATA.skill_data.slice(0, 5);
  const skillColor = [COLORS.cyan, COLORS.amber, COLORS.green, COLORS.purple, COLORS.coral];

  const coocPartners = {
    'Python':     [{ s:'Docker',v:9419 },{ s:'Sql',v:2570 },{ s:'Kubernetes',v:2541 },{ s:'Terraform',v:1317 },{ s:'R',v:1289 },{ s:'Agile',v:997 }],
    'Docker':     [{ s:'Python',v:9419 },{ s:'Sql',v:2570 },{ s:'Kubernetes',v:2541 },{ s:'Terraform',v:1317 },{ s:'R',v:1289 },{ s:'Azure',v:1030 }],
    'Sql':        [{ s:'R',v:1530 },{ s:'Python',v:2570 },{ s:'Docker',v:2570 },{ s:'Kubernetes',v:450 },{ s:'Scrum',v:307 },{ s:'Agile',v:277 }],
    'Kubernetes': [{ s:'Terraform',v:3236 },{ s:'Python',v:2541 },{ s:'Docker',v:2541 },{ s:'Aws S3',v:274 },{ s:'Bigquery',v:268 },{ s:'Azure',v:205 }],
    'Terraform':  [{ s:'Kubernetes',v:3236 },{ s:'Python',v:1317 },{ s:'Docker',v:1317 },{ s:'Azure Databricks',v:180 },{ s:'Bigquery',v:180 },{ s:'Agile',v:124 }],
  };

  body.innerHTML = `<div class="cooc-container">` +
    top5.map((skill, si) => {
      const partners = coocPartners[skill.skill] || [];
      const maxV     = partners[0]?.v || 1;
      return `<div class="cooc-skill">
        <h4 style="color:${skillColor[si]}">${skill.skill}</h4>
        ${partners.map(p => `
          <div class="cooc-bar-row">
            <span class="cooc-bar-label" title="${p.s}">${p.s}</span>
            <div class="cooc-bar-bg">
              <div class="cooc-bar-fill" style="width:${(p.v / maxV * 100).toFixed(1)}%;background:${skillColor[si]}88"></div>
            </div>
            <span class="cooc-bar-count">${(p.v / 1000).toFixed(1)}k</span>
          </div>`).join('')}
      </div>`;
    }).join('') + '</div>';
}

// ═══════════════════════════════════════════
//   HEATMAP (grid-based)
// ═══════════════════════════════════════════
function renderHeatmap() {
  const container = document.getElementById('heatmap-grid');
  if (!container) return;

  const { labels, matrix } = DATA.cooccurrence;
  const n         = labels.length;
  const cellSize  = 30;
  const labelW    = 80;
  const totalW    = labelW + n * cellSize;

  function corrColor(v) {
    if (v >= 1)    return '#00d4ff';
    if (v > 0.5)   return '#0099cc';
    if (v > 0.3)   return '#006699';
    if (v > 0.15)  return '#003355';
    if (v > 0.05)  return '#001a2e';
    if (v < -0.1)  return '#3d0000';
    return '#0c1520';
  }

  const cells = matrix.map((row, i) =>
    row.map((v, j) => {
      const bg    = corrColor(v);
      const textC = Math.abs(v) > 0.2 ? '#e2e8f0' : '#5a7a9a';
      return `<div class="hm-cell" title="${labels[i]} ↔ ${labels[j]}: r=${v.toFixed(3)}"
        style="grid-column:${j + 2};grid-row:${i + 2};background:${bg};color:${textC}">
        ${Math.abs(v) >= 0.05 ? v.toFixed(2) : ''}
      </div>`;
    }).join('')
  ).join('');

  const colLabels = labels.map((l, j) =>
    `<div class="hm-label-row" style="grid-column:${j + 2};grid-row:1;
      writing-mode:vertical-rl;transform:rotate(180deg);
      padding:3px 2px;font-size:.55rem;color:#5a7a9a;text-align:left;
      align-self:end;">${l}</div>`
  ).join('');

  const rowLabels = labels.map((l, i) =>
    `<div class="hm-label-col" style="grid-column:1;grid-row:${i + 2};
      text-align:right;padding-right:6px;font-size:.6rem;color:#5a7a9a;
      display:flex;align-items:center;justify-content:flex-end;">${l}</div>`
  ).join('');

  container.style.cssText = `display:grid;grid-template-columns:${labelW}px ${Array(n).fill(cellSize + 'px').join(' ')};grid-template-rows:60px ${Array(n).fill(cellSize + 'px').join(' ')};width:${totalW}px;`;
  container.innerHTML = colLabels + rowLabels + cells;
}

// ═══════════════════════════════════════════
//   SALARY HEATMAP
// ═══════════════════════════════════════════
function renderSalaryHeatmap() {
  destroyChart('salary-heatmap');
  const ctx = document.getElementById('salary-heatmap-chart');
  if (!ctx) return;
  const levels  = ['Junior','Mid','Senior','Lead','Principal'];
  const salVals = DATA.salary_by_seniority.map(d => d.mean);
  chartInstances['salary-heatmap'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: levels,
      datasets: [{
        label: 'Avg Salary (LPA)',
        data: salVals,
        backgroundColor: salVals.map(v => {
          const pct = (v - 6) / (16 - 6);
          const r   = Math.round(12 + pct * 243);
          const g   = Math.round(21 + pct * 163);
          return `rgba(${r},${g},0,0.85)`;
        }),
        borderRadius: 6, borderSkipped: false,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#ffb800', bodyColor: '#e2e8f0',
          callbacks: { label: c => `  ₹ ${c.parsed.y} LPA (avg)` }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { color: '#a0b8d0', font: { size: 11 } } },
        y: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a', callback: v => v + ' LPA' }, min: 0, max: 18 }
      }
    }
  });
}

// ═══════════════════════════════════════════
//   GEO MAP (SVG-based India map)
// ═══════════════════════════════════════════
const CITY_POS = {
  'Bengaluru': {x:195,y:390}, 'Mumbai':   {x:148,y:310},
  'Hyderabad': {x:210,y:340}, 'Delhi':    {x:205,y:165},
  'Kolkata':   {x:310,y:240}, 'Ahmedabad':{x:140,y:255},
  'Jaipur':    {x:182,y:195}, 'Kochi':    {x:176,y:430},
  'Chennai':   {x:218,y:405}, 'Noida':    {x:215,y:160},
  'Pune':      {x:163,y:320}, 'Gurugram': {x:203,y:165},
  'Pan India (Remote)': {x:250,y:200},
};

function renderGeoMap() {
  const svg = document.getElementById('india-map');
  if (!svg) return;

  const indiaPath = `
    M 200 30 L 230 40 L 270 45 L 310 60 L 340 80 L 360 110 L 365 140
    L 355 170 L 345 195 L 335 220 L 325 245 L 320 270 L 310 295
    L 300 310 L 285 325 L 270 335 L 255 345 L 245 365 L 240 385
    L 235 405 L 228 420 L 220 435 L 215 450 L 210 460
    L 205 455 L 200 440 L 195 425 L 190 410 L 183 395
    L 175 380 L 168 365 L 160 345 L 152 325 L 145 305
    L 138 285 L 135 265 L 130 245 L 125 225 L 120 205
    L 118 185 L 120 165 L 125 145 L 132 125 L 140 108
    L 150 90 L 162 75 L 175 62 L 188 50 Z`;
  const kashmirPath   = `M 188 50 L 200 30 L 205 18 L 195 15 L 182 20 L 172 32 L 165 45 L 175 62 Z`;
  const northeastPath = `M 310 60 L 340 55 L 365 65 L 380 85 L 375 105 L 360 110 L 340 80 Z`;

  svg.innerHTML = `
    <defs>
      <radialGradient id="mapGrad" cx="50%" cy="50%" r="50%">
        <stop offset="0%"   style="stop-color:#0a1f30"/>
        <stop offset="100%" style="stop-color:#050a0f"/>
      </radialGradient>
      <filter id="glow">
        <feGaussianBlur stdDeviation="3" result="blur"/>
        <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
      </filter>
    </defs>
    <path d="${indiaPath}"    fill="#0a1f30" stroke="#1a2f45" stroke-width="1.5"/>
    <path d="${kashmirPath}"  fill="#0a1f30" stroke="#1a2f45" stroke-width="1"/>
    <path d="${northeastPath}" fill="#0a1f30" stroke="#1a2f45" stroke-width="1"/>
    ${[1,2,3,4].map(i=>`<line x1="${120+i*50}" y1="30" x2="${120+i*50}" y2="470" stroke="#1a2f45" stroke-width=".5" stroke-dasharray="4,4" opacity=".4"/>`).join('')}
    ${[1,2,3,4,5,6].map(i=>`<line x1="118" y1="${30+i*70}" x2="382" y2="${30+i*70}" stroke="#1a2f45" stroke-width=".5" stroke-dasharray="4,4" opacity=".4"/>`).join('')}
  `;

  const maxCount = Math.max(...DATA.city_data.map(d => d.count));

  DATA.city_data.forEach((d, idx) => {
    const pos = CITY_POS[d.city];
    if (!pos) return;
    const r   = 6 + (d.count / maxCount) * 32;
    const pct = d.count / maxCount;

    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    g.setAttribute('class', 'geo-city-dot');
    g.setAttribute('data-city', d.city);
    g.setAttribute('data-count', d.count);
    g.style.cursor = 'pointer';

    const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    circle.setAttribute('cx', pos.x); circle.setAttribute('cy', pos.y); circle.setAttribute('r', r);
    circle.setAttribute('fill', pct > 0.7 ? 'rgba(255,184,0,0.7)' : pct > 0.4 ? 'rgba(0,212,255,0.7)' : 'rgba(0,180,216,0.6)');
    circle.setAttribute('stroke', pct > 0.7 ? COLORS.amber : COLORS.cyan);
    circle.setAttribute('stroke-width', '1.5');
    circle.style.filter = 'url(#glow)';

    const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
    text.setAttribute('x', pos.x); text.setAttribute('y', pos.y - r - 5);
    text.setAttribute('text-anchor', 'middle');
    text.setAttribute('font-size', '9');
    text.setAttribute('font-family', 'JetBrains Mono, monospace');
    text.setAttribute('fill', '#e2e8f0');
    text.setAttribute('opacity', '0.8');
    text.textContent = d.city.split('(')[0].trim();

    g.appendChild(circle); g.appendChild(text);

    g.addEventListener('mouseenter', () => {
      const tt = document.getElementById('city-tooltip');
      tt.style.display = 'block';
      tt.innerHTML = `<b>${d.city}</b><br><span>${d.count.toLocaleString()}</span> postings<br>#${idx + 1} ranked city`;
    });
    g.addEventListener('mousemove', e => {
      const tt   = document.getElementById('city-tooltip');
      const rect = svg.getBoundingClientRect();
      tt.style.left = (e.clientX - rect.left + 14) + 'px';
      tt.style.top  = (e.clientY - rect.top  - 10) + 'px';
    });
    g.addEventListener('mouseleave', () => {
      document.getElementById('city-tooltip').style.display = 'none';
    });

    svg.appendChild(g);
  });
}

function renderCityTable() {
  const table = document.getElementById('city-table');
  if (!table) return;
  const maxCount = DATA.city_data[0].count;
  table.innerHTML = DATA.city_data.slice(0, 12).map((d, i) => `
    <tr>
      <td>${i + 1}</td>
      <td><b>${d.city}</b>
        <div class="city-bar-bg"><div class="city-bar" style="width:${(d.count / maxCount * 100).toFixed(1)}%"></div></div>
      </td>
      <td>${d.count.toLocaleString()}</td>
    </tr>`).join('');
}

// ═══════════════════════════════════════════
//   SKILL × SENIORITY GROUPED BAR
// ═══════════════════════════════════════════
function renderSkillSeniority() {
  destroyChart('skill-seniority');
  const ctx = document.getElementById('skill-seniority-chart');
  if (!ctx) return;
  const labels    = DATA.top8_labels;
  const levels    = DATA.skill_by_seniority;
  const lvlColors = [COLORS.green, COLORS.cyan, COLORS.amber, COLORS.purple, COLORS.coral];

  chartInstances['skill-seniority'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: levels.map((lvl, i) => ({
        label: lvl.level,
        data: labels.map(s => lvl[s] || 0),
        backgroundColor: lvlColors[i] + '99',
        borderColor: lvlColors[i],
        borderWidth: 1,
        borderRadius: 3,
      }))
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { position: 'bottom', labels: { color: '#5a7a9a', usePointStyle: true, pointStyleWidth: 8, padding: 12 } },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: { label: c => `${c.dataset.label}: ${c.parsed.y.toLocaleString()}` }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { color: '#5a7a9a', maxRotation: 20, font: { size: 10 } } },
        y: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a', callback: v => v.toLocaleString() } }
      }
    }
  });
}

// ═══════════════════════════════════════════
//   JOB TITLES
// ═══════════════════════════════════════════
function renderJobTitles() {
  destroyChart('jobtitle');
  const ctx = document.getElementById('jobtitle-chart');
  if (!ctx) return;
  const sorted = [...DATA.job_titles].sort((a, b) => a.count - b.count);
  chartInstances['jobtitle'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: sorted.map(d => d.title),
      datasets: [{
        data: sorted.map(d => d.count),
        backgroundColor: sorted.map((_, i) => PALETTE[i % PALETTE.length] + '88'),
        borderColor: sorted.map((_, i) => PALETTE[i % PALETTE.length]),
        borderWidth: 1, borderRadius: 3,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      indexAxis: 'y',
      plugins: {
        legend: { display: false },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: { label: c => `  ${c.parsed.x.toLocaleString()} postings` }
        }
      },
      scales: {
        x: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { color: '#5a7a9a' } },
        y: { grid: { display: false }, ticks: { color: '#e2e8f0', font: { size: 9 } } }
      }
    }
  });
}

// ═══════════════════════════════════════════
//   SKILL CATEGORY POLAR AREA
// ═══════════════════════════════════════════
function renderSkillCat() {
  destroyChart('skillcat');
  const ctx = document.getElementById('skillcat-chart');
  if (!ctx) return;
  const cats = {
    'Core Language':  9419 + 6282 + 3044,
    'Containerisation': 9419 + 6228 + 3125,
    'AWS Cloud':      2187 + 2178 + 2120 + 2109 + 2129,
    'Azure Cloud':    2137 + 2109 + 2098,
    'GCP/BigQuery':   2113 + 2042,
    'Databases':      1709 + 1694,
    'Agile/Process':  2079 + 2056,
    'Soft Skills':    2067 + 1995 + 1967 + 2023 + 1925,
  };
  chartInstances['skillcat'] = new Chart(ctx, {
    type: 'polarArea',
    data: {
      labels: Object.keys(cats),
      datasets: [{
        data: Object.values(cats),
        backgroundColor: PALETTE.slice(0, 8).map(c => c + '77'),
        borderColor: PALETTE.slice(0, 8),
        borderWidth: 1.5,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { position: 'right', labels: { color: '#a0b8d0', font: { size: 9 }, usePointStyle: true, pointStyleWidth: 8, padding: 10 } },
        tooltip: {
          backgroundColor: '#0c1520', borderColor: '#1a2f45', borderWidth: 1,
          titleColor: '#00d4ff', bodyColor: '#e2e8f0',
          callbacks: { label: c => `  ${c.parsed.r.toLocaleString()} mentions` }
        }
      },
      scales: { r: { grid: { color: 'rgba(26,47,69,0.4)' }, ticks: { display: false } } }
    }
  });
}

// ═══════════════════════════════════════════
//   TAB SWITCHING
// ═══════════════════════════════════════════
function switchTab(name, btn) {
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById('tab-' + name).classList.add('active');
  if (btn) btn.classList.add('active');

  if (name === 'heatmap')   { renderHeatmap(); renderSalaryHeatmap(); }
  if (name === 'geo')       { renderGeoMap(); renderCityTable(); }
  if (name === 'breakdown') { renderSkillSeniority(); renderJobTitles(); renderSkillCat(); }
  if (name === 'skills')    { renderSkillFreq(); renderSkillTrend(); renderCooc(); }
}

// ═══════════════════════════════════════════
//   REFRESH ON FILTER CHANGE
// ═══════════════════════════════════════════
function refreshAllCharts() {
  const activeTab = document.querySelector('.tab-panel.active')?.id?.replace('tab-', '');
  renderTrend();
  if (activeTab === 'skills') { renderSkillFreq(); renderSkillTrend(); }
}

// ═══════════════════════════════════════════
//   INIT
// ═══════════════════════════════════════════
window.addEventListener('DOMContentLoaded', () => {
  const slider = document.getElementById('month-slider');
  slider.style.setProperty('--pct', '100%');

  renderTrend();
  renderDonuts();
  renderSeniority();
  renderSalaryBars();

  const observer = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) e.target.style.animationPlayState = 'running';
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('.reveal').forEach(el => {
    el.style.animationPlayState = 'paused';
    observer.observe(el);
  });
});
