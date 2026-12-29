'use strict';

const $ = selector => document.querySelector(selector);
const $$ = selector => Array.from(document.querySelectorAll(selector));
const company = $('#company').textContent;
const types = { license: '营业证照', system: '体系认证', contract: '历史合同' };
const statuses = { valid: '有效', soon: '即将到期', review: '待复核' };
const scopes = { all: '档案目录', picked: '已选清单', recent: '最近查看' };
const size = 4;
const records = [
  {
    name: '企业法人营业执照', number: '91330110MA2XH8K46P', type: 'license',
    dept: '综合管理部', owner: '林知远', start: '2022-03-08', end: '长期', status: 'valid',
    details: { 登记机关: '杭州市余杭区市场监督管理局', 经营范围: '智能装备制造、工业自动化系统集成及技术服务' }
  },
  {
    name: 'ISO 9001 质量管理体系认证证书', number: '00124Q302186R1M', type: 'system',
    dept: '质量管理部', owner: '陈静', start: '2024-01-19', end: '2027-01-18', status: 'soon',
    details: { 认证机构: '方舟质量认证中心', 认证范围: '智能制造装备及配套控制系统的设计、生产与服务' }
  },
  {
    name: '智能产线设备采购合同', number: 'XH-CG-2026-018', type: 'contract',
    dept: '采购供应部', owner: '宋予安', start: '2026-09-01', end: '2028-08-31', status: 'review',
    details: { 合同相对方: '宁波景川机电设备有限公司', 合同金额: '¥ 1,680,000.00', 复核事项: '核对验收单与合同设备清单' }
  },
  {
    name: '高新技术企业证书', number: 'GR202533001286', type: 'license',
    dept: '技术研发部', owner: '陆清', start: '2025-11-12', end: '2028-11-11', status: 'valid',
    details: { 发证机构: '浙江省科学技术厅等三部门', 技术领域: '先进制造与自动化' }
  },
  {
    name: 'ISO 14001 环境管理体系认证证书', number: '00125E309627R0M', type: 'system',
    dept: '安全环保部', owner: '许岑', start: '2025-04-17', end: '2028-04-16', status: 'valid',
    details: { 认证机构: '方舟质量认证中心', 认证范围: '智能装备制造及相关管理活动' }
  },
  {
    name: '工业软件运维服务合同', number: 'XH-FW-2025-036', type: 'contract',
    dept: '信息技术部', owner: '沈秋', start: '2025-02-01', end: '2027-01-31', status: 'soon',
    details: { 合同相对方: '杭州栖云信息技术有限公司', 合同金额: '¥ 248,000.00', 服务范围: '生产执行系统运维与版本升级' }
  },
  {
    name: '排污许可证', number: '91330110MA2XH8K46P001U', type: 'license',
    dept: '安全环保部', owner: '许岑', start: '2023-08-10', end: '2028-08-09', status: 'valid',
    details: { 发证机构: '杭州市生态环境局', 许可范围: '金属加工及设备装配生产线' }
  },
  {
    name: '精密零部件供应框架合同', number: 'XH-GY-2026-023', type: 'contract',
    dept: '采购供应部', owner: '宋予安', start: '2026-06-15', end: '2028-06-14', status: 'valid',
    details: { 合同相对方: '嘉兴和明精密机械有限公司', 结算方式: '按月核对订单据实结算', 采购内容: '伺服电机组件及精密轴承' }
  },
  {
    name: 'ISO 45001 职业健康安全管理体系认证证书', number: '00124S301542R0M', type: 'system',
    dept: '安全环保部', owner: '许岑', start: '2024-02-09', end: '2027-02-08', status: 'soon',
    details: { 认证机构: '方舟质量认证中心', 认证范围: '装配车间及研发中心的职业健康安全管理' }
  },
  {
    name: '智能仓储系统集成合同', number: 'XH-JC-2025-071', type: 'contract',
    dept: '工程项目部', owner: '顾凡', start: '2025-07-01', end: '2028-06-30', status: 'valid',
    details: { 合同相对方: '绍兴辰屿物流科技有限公司', 合同金额: '¥ 3,260,000.00', 项目地点: '杭州余杭生产基地' }
  },
  {
    name: 'ISO 27001 信息安全管理体系认证证书', number: 'ISMS26-0571-0862', type: 'system',
    dept: '信息技术部', owner: '沈秋', start: '2026-12-10', end: '2029-12-09', status: 'review',
    details: { 认证机构: '明澜信息技术认证中心', 认证范围: '工业控制软件的开发和维护', 复核事项: '核对新版认证范围及附件页' }
  },
  {
    name: '数控机床维保合同', number: 'XH-WB-2025-062', type: 'contract',
    dept: '设备保障部', owner: '唐屿', start: '2025-10-01', end: '2028-09-30', status: 'valid',
    details: { 合同相对方: '苏州明辰工业服务有限公司', 合同金额: '¥ 376,500.00', 服务范围: '数控车间设备年度保养与故障检修' }
  }
];

const picked = new Set();
let recent = [];
const state = { scope: 'all', type: 'all', status: '', page: 1, sort: 0, layout: 'list', active: null };
const narrow = matchMedia('(max-width: 710px)');
const small = matchMedia('(max-width: 980px)');
const viewer = $('#viewer');
const help = $('#help-panel');
const inspector = $('#inspector');
const query = $('#query');
const rows = $('#rows');
const checkPage = $('#check-page');
const download = $('#export');
const icon = name => `<svg class="icon" aria-hidden="true"><use href="#${name}"/></svg>`;
const folder = type => `<svg class="folder" aria-hidden="true"><use href="#art-${type}"/></svg>`;
const badge = ({status}) => `<span class="badge ${status}">${statuses[status]}</span>`;
const byNumber = new Map(records.map(record => [record.number, record]));
let found = [], visible = [], pageCount = 1;

$$('[data-icon]').forEach(element => element.outerHTML = icon(element.dataset.icon));
if (/Mac|iPhone|iPad/.test(navigator.platform)) $('#shortcut').textContent = 'Cmd K';

$('.waves').innerHTML = Array.from({length: 24}, (_, i) =>
  `<path d="M-30 ${120 - i * 1.1}C120 ${85 - i * 4} 130 ${190 - i * 6} 343 ${-44 + i * 4}"/>`
).join('');

$('#statuses').innerHTML = Object.entries(statuses).map(([key, label]) => `
  <button class="atelier-pastel-tile ${key}" data-status="${key}" aria-label="${label}" aria-pressed="false">
    <span class="tile-label"><span class="atelier-icon-well">${icon(key)}</span>${label}</span>
    <span class="metric"><strong></strong>份</span><span class="corner">${icon('arrow')}</span>
  </button>`).join('');

function statistics(source) {
  $('#scope').textContent = state.scope === 'all' ? '在库档案' : scopes[state.scope];
  $('#total').textContent = source.length;
  const years = [...new Set(records.map(r => r.start.slice(0, 4)))].sort();
  const counts = years.map(year => source.filter(r => r.start.startsWith(year)).length);
  const max = Math.max(1, ...counts);
  const captions = years.map((year, index) => `${year} 年生效 ${counts[index]} 份`);
  $('#chart').setAttribute('aria-label', captions.join('，'));
  $('#chart').innerHTML = counts.map((count, i) => `
    <span title="${captions[i]}">
      <i class="atelier-glass-bar ${i === counts.indexOf(max) ? 'peak' : ''}" style="height:${Math.max(2, 100 * count / max)}%"></i>
      <small>${years[i].slice(2)}</small>
    </span>`).join('');
  $$('[data-status]').forEach(button => {
    const value = button.dataset.status;
    const active = value === state.status;
    button.setAttribute('aria-pressed', active);
    button.querySelector('strong').textContent = source.filter(r => r.status === value).length;
    button.querySelector('.corner').innerHTML = icon(active ? 'checked' : 'arrow');
  });
}

function selectScope(scope) {
  state.scope = scope;
  resetFilters();
}

function resetFilters() {
  state.type = 'all';
  state.status = '';
  state.sort = 0;
  query.value = '';
  render(1);
}

function render(page = 1, active = null) {
  const source = state.scope === 'recent' ? recent.map(key => byNumber.get(key))
    : records.filter(r => state.scope === 'all' || picked.has(r.number));
  statistics(source);
  const term = query.value.trim().toLowerCase();
  found = source.filter(r =>
    (state.type === 'all' || state.type === r.type) &&
    (!state.status || state.status === r.status) &&
    (r.name.toLowerCase().includes(term) || r.number.toLowerCase().includes(term)));
  if (state.sort) {
    const expiry = r => r.end === '长期' ? '9999' : r.end;
    found.sort((a, b) => state.sort * expiry(a).localeCompare(expiry(b)));
  }
  pageCount = Math.max(1, Math.ceil(found.length / size));
  state.page = Math.min(Math.max(1, page), pageCount);
  const offset = (state.page - 1) * size;
  visible = found.slice(offset, offset + size);
  state.active = visible.includes(active) ? active : visible[0];
  $$('[data-page]').forEach(button => {
    if (button.dataset.page === state.scope) button.setAttribute('aria-current', 'page');
    else button.removeAttribute('aria-current');
  });
  $$('[data-view]').forEach(button => button.setAttribute('aria-pressed', button.dataset.view === state.type));
  $('#list-heading').textContent = scopes[state.scope];
  $('#results').textContent = `共 ${found.length} 份`;
  $('#clear-query').hidden = !query.value;
  $('#shortcut').hidden = !!query.value;
  $('#sort-expiry').dataset.order = state.sort;
  $('#sort-expiry').title = ['默认顺序', '有效期从近到远', '有效期从远到近'][state.sort === -1 ? 2 : state.sort];
  $('#sort-expiry').setAttribute('aria-label', '有效期至，' + $('#sort-expiry').title + '，点击切换排序');
  rows.hidden = !found.length;
  $('#empty').hidden = !!found.length;
  if (!found.length) {
    const emptyScope = !source.length;
    $('#empty-title').textContent = !emptyScope ? '没有匹配的档案' : state.scope === 'picked' ? '还没有勾选档案' : '暂无查看记录';
    $('#empty-hint').textContent = emptyScope ? '返回档案库浏览全部资料' : '请更换关键词或清空筛选条件';
    $('#recover span').textContent = emptyScope ? '返回档案库' : '清空筛选';
    $('#recover').onclick = () => {
      if (emptyScope) selectScope('all');
      else resetFilters();
      query.focus();
    };
  }
  renderRows();
  $('#page-info').textContent = found.length ? `第 ${offset + 1}–${offset + visible.length} 份，共 ${found.length} 份` : '共 0 份';
  $('#pages').innerHTML = `
    <button data-go="prev" aria-label="上一页" ${state.page === 1 ? 'disabled' : ''}>${icon('before')}</button>
    ${Array.from({length: pageCount}, (_, i) => `<button data-go="${i + 1}" aria-label="第 ${i + 1} 页" ${state.page === i + 1 ? 'aria-current="page"' : ''}>${i + 1}</button>`).join('')}
    <button data-go="next" aria-label="下一页" ${state.page === pageCount ? 'disabled' : ''}>${icon('after')}</button>`;
  updatePanel();
}

function renderRows() {
  $('.records').dataset.style = state.layout;
  $$('[data-layout]').forEach(b => b.setAttribute('aria-pressed', state.layout === b.dataset.layout));
  rows.innerHTML = visible.map(r => `
    <li class="record ${r.type}" data-key="${r.number}">
      <label class="atelier-check-label"><input type="checkbox" class="atelier-check" aria-label="勾选${r.name}"></label>
      <button class="record-open" aria-label="查看${r.name}，${types[r.type]}，${r.number}，${r.dept}，有效期至${r.end}，${statuses[r.status]}">
        ${state.layout === 'grid' ? `<span class="atelier-card-preview">${folder(r.type)}</span>` : ''}
        <span class="record-name">
          <span class="file-icon" title="${types[r.type]}">${icon(r.type)}</span>
          <span class="identity"><b title="${r.name}">${r.name}</b><span class="code">${r.number}</span></span>
        </span>
        <span class="department">${r.dept}</span>
        <span class="end">${r.end}</span>
        ${badge(r)}
      </button>
    </li>`).join('');
  rows.scrollTop = 0;
  syncSelection();
  markActive();
}

function syncSelection() {
  let local = 0;
  $$('.record').forEach(row => {
    const selected = picked.has(row.dataset.key);
    row.querySelector('input').checked = selected;
    row.classList.toggle('chosen', selected);
    if (selected) local++;
  });
  checkPage.disabled = !visible.length;
  checkPage.checked = local > 0 && local === visible.length;
  checkPage.indeterminate = local > 0 && local < visible.length;
  $('#indicator').hidden = picked.size === 0;
  $('#selected').textContent = picked.size;
  $('#elsewhere').textContent = picked.size > local ? `（${picked.size - local} 份不在本页）` : '';
  $('#uncheck').disabled = !picked.size;
  $('.insights').classList.toggle('has-selection', !!picked.size);
  download.disabled = !picked.size;
  download.title = picked.size ? `导出全部已选的 ${picked.size} 份档案` : '请先勾选档案';
}

function changeSelection(items, checked) {
  items.forEach(key => checked ? picked.add(key) : picked.delete(key));
  if (state.scope !== 'picked') return syncSelection();
  const index = visible.findIndex(r => r.number === items[0]);
  render(state.page, state.active);
  const targets = $$('.record input');
  (targets[Math.min(index, targets.length - 1)] || $('#recover')).focus();
}

function markActive() {
  $$('.record').forEach(row => {
    const current = state.active?.number === row.dataset.key && (!small.matches || viewer.open);
    row.classList.toggle('atelier-active-row', current);
    row.querySelector('button').setAttribute('aria-expanded', current);
  });
}

function updatePanel() {
  markActive();
  const record = state.active;
  $('#detail-scroll').hidden = !record;
  $('#no-preview').hidden = !!record;
  $('#expand-record').hidden = !record || viewer.open;
  $('#close-record').hidden = !record;
  if (!record) return;
  const index = found.indexOf(record);
  const { name, type, number, dept, owner, start, end, details } = record;
  const stage = $('#stage');
  stage.className = 'stage ' + type;
  stage.querySelector('.folder')?.remove();
  stage.insertAdjacentHTML('afterbegin', folder(type));
  $('#position').textContent = `${index + 1} / ${found.length}`;
  $('#prior').disabled = index < 1;
  $('#next').disabled = index === found.length - 1;
  $('#category-chip').innerHTML = icon(type) + types[type];
  const info = {
    [type === 'contract' ? '合同编号' : '证件编号']: number,
    [type === 'contract' ? '签约主体' : '企业名称']: company,
    归口部门: dept + ' · ' + owner,
    生效日期: start,
    有效期至: end,
    ...details
  };
  $('#metadata').innerHTML = `
    <div class="detail-title"><h3 class="atelier-balanced-title">${name}</h3>${badge(record)}</div>
    <dl>${Object.entries(info).map(([key, value]) => `<dt>${key}</dt><dd>${value}</dd>`).join('')}</dl>`;
  $('#detail-scroll').scrollTop = 0;
}

function remember(record) {
  if (state.scope !== 'recent') recent = [record.number, ...recent.filter(key => key !== record.number)];
}

function enlarge() {
  if (!state.active || viewer.open) return;
  remember(state.active);
  viewer.append(inspector);
  viewer.showModal();
  updatePanel();
  $('#close-record').focus();
}

function closePanel() {
  if (viewer.open) {
    viewer.close();
    return;
  }
  const last = $('.atelier-active-row .record-open');
  state.active = null;
  updatePanel();
  last?.focus({ preventScroll: true });
}

function openAt(index, focusRow = false) {
  const record = found[index];
  if (!record) return;
  remember(record);
  const page = Math.floor(index / size) + 1;
  if (state.page !== page) render(page, record);
  else {
    state.active = record;
    updatePanel();
  }
  if (small.matches && !viewer.open && !focusRow) enlarge();
  if (focusRow) $$('.record-open')[index % size]?.focus();
}

function step(by) {
  openAt(found.indexOf(state.active) + by);
  const target = $(by === 1 ? '#next' : '#prior');
  if (target.disabled) $(by === 1 ? '#prior' : '#next').focus();
}

viewer.addEventListener('close', () => {
  $('#inspector-slot').append(inspector);
  updatePanel();
  if (!small.matches) $('#expand-record').focus();
  else $$('.record-open')[visible.indexOf(state.active)]?.focus({preventScroll: true});
});
small.addEventListener('change', markActive);
narrow.addEventListener('change', () => {
  if (narrow.matches && state.layout === 'grid') {
    state.layout = 'list';
    renderRows();
  }
});
$('#prior').onclick = () => step(-1);
$('#next').onclick = () => step(1);
$('#expand-record').onclick = enlarge;
$('#close-record').onclick = closePanel;
$('#open-help').onclick = () => help.showModal();
$('#close-help').onclick = () => help.close();
[viewer, help].forEach(dialog => dialog.addEventListener('click', e => {
  if (e.target !== dialog) return;
  const bounds = dialog.getBoundingClientRect();
  if (e.clientX < bounds.left || e.clientX > bounds.right || e.clientY < bounds.top || e.clientY > bounds.bottom) dialog.close();
}));

$$('[data-page]').forEach(button => button.onclick = () => selectScope(button.dataset.page));
$$('[data-view]').forEach(button => button.onclick = () => {
  state.type = button.dataset.view;
  render();
});
$$('[data-status]').forEach(button => button.onclick = () => {
  state.status = button.dataset.status === state.status ? '' : button.dataset.status;
  render();
});
$$('[data-layout]').forEach(button => button.onclick = () => {
  state.layout = button.dataset.layout;
  renderRows();
});
$('#sort-expiry').onclick = () => {
  state.sort = state.sort === 0 ? 1 : state.sort === 1 ? -1 : 0;
  render();
};
$('#pages').onclick = e => {
  const button = e.target.closest('[data-go]');
  if (!button) return;
  const dest = button.dataset.go;
  render(dest === 'prev' ? state.page - 1 : dest === 'next' ? state.page + 1 : Number(dest));
  const same = $(`[data-go="${dest}"]`);
  (same.disabled ? $('#pages [aria-current]') : same).focus({preventScroll: true});
};
query.oninput = () => render();
$('#clear-query').onclick = () => {
  query.value = '';
  render();
  query.focus();
};
$('#reset').onclick = resetFilters;
checkPage.onchange = () => changeSelection(visible.map(r => r.number), checkPage.checked);
rows.onchange = e => changeSelection([e.target.closest('[data-key]').dataset.key], e.target.checked);
rows.onclick = e => {
  const button = e.target.closest('.record-open');
  if (button && (e.detail === 0 || !window.getSelection().toString())) {
    openAt(found.indexOf(byNumber.get(button.closest('[data-key]').dataset.key)));
  }
};
$('#uncheck').onclick = () => {
  picked.clear();
  if (state.scope === 'picked') render();
  else syncSelection();
  (checkPage.disabled ? $('#recover') : checkPage).focus({preventScroll: true});
};

document.addEventListener('keydown', e => {
  if (e.isComposing) return;
  if (e.key === 'Tab' && (viewer.open || help.open)) {
    const controls = $$('dialog[open] button:enabled:not([hidden])');
    const first = controls[0], last = controls.at(-1);
    if (e.target === (e.shiftKey ? first : last)) {
      e.preventDefault();
      (e.shiftKey ? last : first).focus();
    }
  }
  if (help.open) return;
  if (viewer.open) {
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') step(e.key === 'ArrowLeft' ? -1 : 1);
    return;
  }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
    e.preventDefault();
    query.focus();
    query.select();
  } else if (e.key === 'Escape' && !small.matches && state.active) {
    e.preventDefault();
    closePanel();
  } else if (['ArrowUp', 'ArrowDown'].includes(e.key) && e.target.closest('.record-open')) {
    e.preventDefault();
    const current = byNumber.get(e.target.closest('[data-key]').dataset.key);
    openAt(found.indexOf(current) + (e.key === 'ArrowDown' ? 1 : -1), true);
  }
});

const csvCell = value => '"' + value.replaceAll('"', '""') + '"';
let toastTimer;
download.onclick = () => {
  if (!picked.size) return;
  const lines = [['档案名称', '证件/合同编号', '所属分类', '归口部门', '有效期至', '状态', '生效日期', '经办人', '企业名称']];
  for (const r of records) {
    if (picked.has(r.number)) lines.push([r.name, r.number, types[r.type], r.dept, r.end, statuses[r.status], r.start, r.owner, company]);
  }
  const csv = lines.map(line => line.map(csvCell).join(',')).join('\r\n');
  const blob = new Blob(['\uFEFF', csv, '\r\n'], {type: 'text/csv;charset=utf-8'});
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = company + '-已选档案清单.csv';
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  const toast = $('#toast');
  toast.textContent = `已生成 CSV 清单，共 ${picked.size} 份档案`;
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.hidden = true, 2600);
};

render();
