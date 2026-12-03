// 下見用: 「今日」を任意の日付にずらして、扉の開き具合を確認できるバー。本番では外す。
(function(){
  const D = window.DOORS, key = 'adv:' + location.pathname;
  const q = new URLSearchParams(location.search);
  let day = +(q.get('day') || 7);                     // 何枚目まで解禁されているか
  let opened = new Set(JSON.parse(localStorage.getItem(key) || '[]'));
  const fns = [];
  const fmt = s => new Date(s + 'T00:00').toLocaleDateString('en-US', {month:'short', day:'numeric'});
  const ADV = window.ADV = {
    get day(){return day}, opened, fmt,
    isOpen: n => n < day || opened.has(n),          // 前日までの扉は開封済み扱い
    canOpen: n => n <= day,
    open(n){ if(n > day) return false; opened.add(n); localStorage.setItem(key, JSON.stringify([...opened])); return true },
    on(fn){ fns.push(fn) },
    daysLeft: () => D.length - day + 1
  };
  const bar = document.createElement('div'); bar.className = 'devbar';
  bar.innerHTML = `<b>DRAFT</b><span class=pl>Pretend today is</span><input type=range min=1 max=${D.length} value=${day}><output></output><button>Reset</button>`;
  const r = bar.querySelector('input'), o = bar.querySelector('output');
  const set = v => { day = +v; o.textContent = fmt(D[day-1].unlock); if (!q.has('nobar')) {} fns.forEach(f => f()) };
  r.oninput = e => set(e.target.value);
  bar.querySelector('button').onclick = () => { opened.clear(); localStorage.removeItem(key); set(day) };
  if (!q.has('nobar')) document.body.prepend(bar);
  o.textContent = fmt(D[day-1].unlock);
})();
